# note-ai

模型搭建工作流仓库。搭建方式参考 [413hy/notebook-ai](https://github.com/413hy/notebook-ai)（Colab notebook 入口、权重缓存、依赖与模型锁版本），每个项目按三角色流程推进：

**需求整理 → 实现 → 测试验收**（不通过附原因打回实现，修完重新验收）

- [WORKFLOW.md](WORKFLOW.md)：流程总览、交接模板、搭建约定
- `prompts/`：三个角色的任务说明
  - `01-requirements.md` 需求整理
  - `02-implementation.md` 实现
  - `03-acceptance.md` 测试验收
- `tools/validate_notebook.py`：提交前校验，CI 自动跑同一套
