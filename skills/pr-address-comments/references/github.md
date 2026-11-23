# GitHub API reference for PR feedback

Use authenticated `gh`; never print credentials.

## Read feedback

```sh
gh api user --jq .login
git remote get-url origin
gh pr view <number> --repo <owner/repo> --json number,url,state,author,baseRefName,baseRefOid,headRefName,headRefOid
gh api --paginate repos/<owner>/<repo>/pulls/<number>/reviews
gh api --paginate repos/<owner>/<repo>/issues/<number>/comments
```

REST review-comment IDs do not include thread resolution status. Fetch all review threads via GraphQL (`-F` for numeric `number`, paginate `reviewThreads` and any nested `comments` with `hasNextPage`):

```graphql
query ($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      headRefOid
      reviewThreads(first: 100, after: $after) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isResolved
          isOutdated
          path
          line
          startLine
          comments(first: 100) {
            pageInfo { hasNextPage endCursor }
            nodes {
              id
              databaseId
              author { login }
              body
              createdAt
              path
              line
              originalLine
            }
          }
        }
      }
    }
  }
}
```

## Write actions (explicit approval required)

Re-fetch PR state, head SHA, and affected threads/body immediately before writing.

| Action | Operation |
| --- | --- |
| Reply to inline thread | `POST repos/<owner>/<repo>/pulls/<number>/comments/<rootDatabaseId>/replies` (`{ "body": "..." }`) — requires REST `databaseId` of root comment |
| Reply to conversation/summary | `POST repos/<owner>/<repo>/issues/<number>/comments` (`{ "body": "..." }`) |
| Update PR description | `PATCH repos/<owner>/<repo>/pulls/<number>` (`{ "body": "..." }`) |
| Resolve thread | GraphQL `resolveReviewThread(input: { threadId: "<nodeId>" }) { thread { id isResolved } }` — separate approval from replying |

Verify exit status and returned IDs/state for every write; never auto-retry 403/429.
