# [How does systems engineering apply to agentic systems?](https://github.com/databiker/the-way-we-build/issues/622)

Start with a requirement that must hold even when the model chooses a different action. Divide the work among people, software and services. [NASA’s systems engineering handbook](https://www.nasa.gov/reference/4-0-system-design-processes/) calls this division *decomposition*. The architecture determines which parts can act and how they connect. Each interface specifies what one part passes to another and what the receiver must do with it.

Consider one requirement for a coding agent. It may merge a pull request only if the latest proposed commit, called the head, is the one a maintainer approved. Passing along the pull request number and an “approved” flag loses a crucial fact. Another commit can arrive without changing the number.

GitHub’s REST API version `2026-03-10` shows how to preserve that fact. Its [example review](https://docs.github.com/en/rest/pulls/reviews?apiVersion=2026-03-10#list-reviews-for-a-pull-request) pairs `APPROVED` with a `commit_id`. The [synchronous merge endpoint](https://docs.github.com/en/rest/pulls/pulls?apiVersion=2026-03-10#merge-a-pull-request) accepts a `sha` parameter and returns HTTP `409` if the head differs.

Let the model nominate a pull request. Make one tool the agent’s only route to a merge. Have that tool look up a valid maintainer approval, stop if none exists and pass the approved `commit_id` as `sha`. GitHub can then check the head at merge time.

To [verify the integrated system](https://www.nasa.gov/reference/5-0-product-realization/), try two approved, mergeable pull requests in a test repository. Leave one unchanged and expect a successful merge. On the other, push a new commit between approval lookup and merge. Expect HTTP `409`, an unmerged request and no retry with the new commit ID.

That check covers changes to the proposed code. The target branch can still change independently, so compatibility with its latest contents needs a separate test.
