# Project templates

Start a project with a working example, locked dependencies, and checks that
run locally and in GitHub Actions. Each template sets coding standards that
apply whether you write the code yourself or use an agent.

## Choose a template

| Template | Use it for | Included checks |
| --- | --- | --- |
| [Python](python/README.md) | Python 3.13+ packages and command-line tools with uv | Ruff, ty, pytest with 90% coverage, and `uv build` |
| [TypeScript + React](typescript/README.md) | React apps with Node 24, npm, and Vite | Prettier, type-aware ESLint, strict TypeScript, Vitest with 100% per-file coverage, and a production build |

Both templates include a GitHub Actions workflow, issue templates, and a pull
request template.

## Start a project

From this repository's root, run:

```sh
mkdir ../my-project
git archive HEAD:python | tar -x -C ../my-project
git -C ../my-project init
```

Use `HEAD:typescript` for the React template. The archive includes committed
dotfiles and leaves out local environments, dependencies, and build output.

Open the copied `README.md` for setup, project naming, and check commands.
The copied workflow runs on pushes and pull requests in the new GitHub
repository.
