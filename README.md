# 🪐 RepoVerse

**Explore a Git repository as a solar system.** Fly through files, follow imports and revisit earlier commits.

[Launch RepoVerse](https://sorenxuheng.github.io/repoverse/) · [Agent skill](skills/repoverse/SKILL.md) · [Offline exporter](skills/repoverse/scripts/export.py)

[![RepoVerse showing the TraceFold repository](preview.png)](https://sorenxuheng.github.io/repoverse/)

## A first flight

Open the atlas and select **Tour**. Follow the sample from a JSON record through a compiler to its tests. Select **test_fold.py** and look for the cyan arc toward **fold.py**. Under **Versions**, jump between three snapshots of RepoVerse itself. These examples work offline.

Enter a public GitHub URL or owner/repo to explore another project. Drag to rotate, scroll to zoom, or start Orbit. Use Files to search paths, and Versions to load one of the latest 20 commits. Download index.html for a standalone copy.

| Visual | Meaning |
| --- | --- |
| Planet | A tracked file. Color indicates type. Radius scales logarithmically with size and varies with perspective. |
| White satellites | Up to 12 detected declarations in the selected file |
| Cyan arcs | Possible local imports of the selected file, when both endpoints are visible |
| Orbit | A layout guide. Distance has no architectural meaning. |

## 用 Agent 带你读代码

把 [skills/repoverse](skills/repoverse) 复制到用户目录下的 .codex/skills/ 中，开启新会话，然后试试这条指令。

> $repoverse 带我读这个仓库。从入口到核心逻辑再到测试，选出五个关键文件，说明各自的作用，生成能离线打开的星图，并保留最近三个版本。

Agent 阅读源码，选择导览路线并撰写讲解。浏览器负责可视化，不需要模型密钥。也可直接运行 Python 3.10+ 和 Git。

~~~sh
python skills/repoverse/scripts/export.py . atlas.html --history 3
python -m unittest test_export
~~~

Add --tour notes.json to supply your own guided route. Use a JSON object mapping current tracked paths to notes in reading order, for example {"README.md":"Start with the installation steps."}. Open a new output path each time. The default export includes HEAD only. Before sharing, review paths, sizes, commit IDs, symbol names, imports, notes and any historical metadata.

## How it works

The renderer projects tilted 3D orbits onto Canvas 2D, sorts by depth and paints procedurally shaded spheres against a seeded noise field. No external JavaScript packages, assets or build step. The HTML template lives in skills/repoverse/assets. The site copy embeds a guided TraceFold map and three pinned RepoVerse trees.

Public lookup uses GitHub’s REST API directly from your browser. Anonymous rate limits and truncated Git trees can restrict results. The first view samples up to 650 files across up to 80 top-level groups. Filter to find other returned paths. Selecting a small Python or JS/TS file (up to 150 KB) fetches its blob on demand. Regex matching detects common declarations and imports, up to 60 distinct symbols. It can miss aliases and dynamic dependencies or match text in comments. No project code is executed.
