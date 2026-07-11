# OpenGod Vendored Skills (VENDOR.md)

> 这些仓库的源码已**完整打包进本仓库** `vendor/`，不再依赖用户另行 git clone。
> 每个子目录保留其原始 LICENSE 与版权声明。 OpenGod 本身仍是纯 markdown 路由框架，
> 这些 vendored skill 提供的是**方法论文档 + 提示词模板**，真正执行仍依赖宿主工具/模型。

| 仓库 | 源地址 | LICENSE | SKILL.md 数 | 状态 |
|------|--------|---------|------------|------|
| claude-mem | https://github.com/thedotmack/claude-mem | Apache-2.0 | 20 | ✅ 已 vendor |
| gstack | https://github.com/garrytan/gstack | MIT | 59 | ✅ 已 vendor |
| marketingskills | https://github.com/coreyhaines31/marketingskills | MIT | 47 | ✅ 已 vendor |
| skills | https://github.com/mattpocock/skills | MIT | 39 | ✅ 已 vendor |
| ponytail | https://github.com/DietrichGebert/ponytail | MIT | 12 | ✅ 已 vendor |
| superpowers | https://github.com/obra/superpowers | MIT | 14 | ✅ 已 vendor |
| andrej-karpathy-skills | https://github.com/forrestchang/andrej-karpathy-skills | ❌ 无 LICENSE | 1 | ⏭️ 已跳过(红线) |
| ECC | https://github.com/affaan-m/ECC | MIT | 889 | ✅ 已 vendor |
| claude-skills | https://github.com/alirezarezvani/claude-skills | MIT | 775 | ✅ 已 vendor |
| wshobson/agents | https://github.com/wshobson/agents | 未确认 | - | ⚠️ clone 失败 |
| K-Dense-Al/claude-scientific-skills | https://github.com/K-Dense-Al/claude-scientific-skills | 未确认 | - | ⚠️ clone 失败 |

**总计：8 个仓库，1855 个 SKILL.md 文档**（148 MB）

## 红线
- 无 LICENSE / 限制许可证的仓库**绝不**打入 opengod（避免侵权 + 虚假标注）。
- vendor 时**完整保留**原仓库 LICENSE 与版权头，不篡改、不冒名。
- awesome-list 索引类仓库（不含真实 SKILL.md）不计入。
