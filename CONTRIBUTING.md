# Contribution Guidelines

Thanks for helping keep this list useful. Please read these guidelines before you open a pull request.

## What belongs here

An entry should help someone build on Cerebras hardware or the Cerebras Inference API. Good candidates:

- Official Cerebras documentation, repositories, models and programmes.
- Open-source libraries, integrations, tools and examples that use Cerebras directly.
- CSL kernels, compilers and research artifacts that target the Wafer-Scale Engine.
- Peer-reviewed papers or well-documented preprints about Cerebras systems.
- Places where people can get access to Cerebras hardware.

Please don't add:

- Generic "free LLM API" routers or gateways where Cerebras is one provider among many.
- Personal hackathon projects without a README, a demo or recent activity.
- Repositories that are archived, unmaintained for more than 18 months or do not work with a supported SDK release, unless they are the artifact for a published paper.
- Marketing pages, affiliate links or paywalled content.
- Your own project, unless it meets the bar above. Self-promotion is fine when the entry is genuinely useful; say in the pull request that it's yours.

## How to add an entry

1. Search the list first to avoid duplicates.
2. Add one entry per pull request, in the most specific section that fits.
3. Use this format:

   ```markdown
   - [Name](https://link) - Short description that starts with a capital and ends with a period.
   ```

4. Keep descriptions under about 15 words. Describe what the resource does, not how good it is.
5. For CSL and SDK projects, mention the SDK release or hardware generation it was tested on if the repository states it.
6. Link to the canonical source: the GitHub repository, the arXiv abstract page or the official docs page.
7. Make sure the pull request passes the link check and `awesome-lint`.

## Removing or fixing entries

Broken links, archived repositories and outdated descriptions are reported automatically each week as an issue. You can also open a [broken link report](../../issues/new/choose) or send a pull request that fixes or removes the entry.

## Code of conduct

By contributing you agree to follow the [code of conduct](code-of-conduct.md).
