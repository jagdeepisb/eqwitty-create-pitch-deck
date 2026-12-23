# Release requirements

Before publishing a version, run the validation workflow against its exact source commit. Check schema and internal links, history patterns, tests, native PPTX generation, PDF export and rendered pages. Use only fictional fixtures in CI. Review author/committer metadata, third-party rights, repository settings and other public surfaces before changing visibility. Automated checks are not an exhaustive secrets or legal review.

Create an approved version tag and release after validation succeeds on the exact source commit. Publishing a release while the repository is private does not change repository visibility. Verify anonymous access to the canonical creation prompt once the owner makes the repository public. Do not claim cross-agent or native application fidelity testing unless performed.

The initial version is 0.1.0. The VERSION file alone does not establish publication.