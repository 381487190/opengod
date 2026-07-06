# Game Development 游戏开发 — 原生模块

来源融合: 饥荒DST Mod开发 + 通用游戏AI辅助

> 专为"不会写代码但想做游戏Mod"的用户设计。AI 生成代码，你只需要描述想法。

---

## DST 饥荒联机版 Mod 开发（用户核心场景）

### Mod 结构生成

```
用户说: "做一个斗罗大陆唐三的角色Mod"
  │
  ▼
DST Mod 脚手架自动生成:

mods/唐三角色包/
├── modinfo.lua          ← Mod元信息(名称/描述/作者/版本)
├── modmain.lua          ← 主逻辑入口
├── modicon.xml          ← Mod图标
├── modicon.tex          ← 图标纹理
├── scripts/
│   └── prefabs/
│       └── tangsan.lua  ← 唐三角色定义
├── anim/                ← 动画资源目录
├── images/              ← UI/物品图标
└── README.md            ← Mod说明文档
```

### 角色Mod生成模板

```lua
-- tangsan.lua — AI自动生成的唐三角色定义

local assets = {
    Asset("ANIM", "anim/tangsan.zip"),
    Asset("SOUND", "sound/tangsan.fsb"),
}

local function Onbecametangsan(inst)
    -- 唐三专属属性
    inst.components.health:SetMaxHealth(200)
    inst.components.hunger:SetMaxHunger(150)
    inst.components.sanity:SetMaxSanity(300)  -- 精神力强
    
    -- 唐三专属技能
    inst:AddTag("spiritmaster")  -- 魂师标签
    inst:AddTag("tangsan")
end

local function fn()
    local inst = CreateEntity()
    -- AI根据描述自动填充:
    -- "蓝头发、武魂殿服饰、右手有蓝银草武魂"
    inst.entity:AddTransform()
    inst.entity:AddAnimState()
    inst.entity:AddSoundEmitter()
    inst.entity:AddNetwork()
    
    inst.AnimState:SetBank("wilson")
    inst.AnimState:SetBuild("tangsan")
    inst.AnimState:PlayAnimation("idle")
    
    -- 唐三专属对话
    inst.components.talker = {
        lines = {
            "蓝银缠绕！",
            "我的武魂是蓝银草。",
            "小舞，等我。",
            "昊天锤，出来吧！"
        }
    }
    
    return inst
end

return Prefab("tangsan", fn, assets)
```

### Mod 开发场景路由

```
用户想做DST Mod?
  │
  ├─ 新角色
  │   流程: 描述角色 → AI生成prefab脚本 → AI描述动画帧 → 打包
  │   产出: 完整角色Mod文件夹
  │
  ├─ 新物品/装备
  │   流程: 描述物品效果 → AI生成item脚本 + 配方
  │   产出: 物品定义 + 合成配方
  │
  ├─ 新地图
  │   流程: 描述地形/资源/生态 → AI生成地图脚本
  │   产出: level/room 定义文件
  │
  ├─ 新机制/玩法
  │   流程: 描述游戏机制 → AI生成事件系统
  │   产出: 事件监听 + 状态管理
  │
  ├─ NPC/Boss
  │   流程: 描述Boss行为模式 → AI生成brain + stategraph
  │   产出: 完整AI行为树
  │
  └─ UI/界面修改
      流程: 描述界面布局 → AI生成widget脚本
      产出: UI界面文件
```

---

## Lua 脚本生成规则（DST专用）

### 常见代码模式库

```lua
-- 1. 角色基础属性
inst.components.health:SetMaxHealth(200)
inst.components.hunger:SetMaxHunger(150)
inst.components.sanity:SetMaxSanity(200)

-- 2. 自定义配方
local recipe = AddRecipe("custom_item",
    {Ingredient("twigs", 3), Ingredient("flint", 2)},
    GLOBAL.RECIPETABS.SURVIVAL,
    GLOBAL.TECH.SCIENCE_ONE,
    nil, nil, nil, nil,
    "custom_builder_tag"
)

-- 3. 事件监听
inst:ListenForEvent("attacked", function(inst, data)
    -- 被攻击时的反应
end)

-- 4. 定时任务
inst:DoPeriodicTask(5, function(inst)
    -- 每5秒执行
end)

-- 5. 条件触发
if inst.components.sanity:GetPercent() < 0.3 then
    -- 低理智值效果
end

-- 6. 物品效果
inst.components.edible.healthvalue = 20
inst.components.edible.hungervalue = 75
inst.components.edible.sanityvalue = 10
```

---

## 通用游戏开发辅助

### 场景路由

```
用户想做游戏?
  │
  ├─ 2D像素/平台游戏
  │   └─ 推荐: Godot + GDScript (AI可直接生成)
  │
  ├─ 文字冒险/视觉小说
  │   └─ 推荐: Ren'Py (AI生成剧本 + 脚本)
  │
  ├─ 网页小游戏
  │   └─ 推荐: HTML5 Canvas / Phaser.js (纯前端)
  │
  ├─ DST/Minecraft Mod
  │   └─ 推荐: Lua脚本 (本模块核心)
  │
  └─ 游戏素材生成
      └─ 推荐: agnes-image-gen (角色立绘/场景/物品图标)
```

### 游戏素材生成链路

```
角色设计 → agnes-image-gen → 角色立绘/头像
场景设计 → agnes-image-gen → 场景背景
物品设计 → agnes-image-gen → 物品图标
动画帧   → ai-manhua-storyboard-director → 帧序列描述
配音     → voice-audio → 角色配音
```

---

## DST Mod 发布检查清单

AI 生成 Mod 后自动检查：

```
□ modinfo.lua 文件完整 (name/description/author/version)
□ 所有 prefab 文件无语法错误
□ 动画资源路径正确
□ 物品配方无冲突
□ 角色标签(tag)命名唯一
□ 与已有Mod无重复ID
□ modicon 图片存在且格式正确
□ README.md 包含使用说明
```

---

## 在 OpenGod 中的执行方式

```
用户说"做DST Mod" / "创建角色" / "设计游戏"
  │
  ├─ 游戏类型?
  │   ├─ DST饥荒 → 本模块主导 (Lua + prefab)
  │   ├─ 网页游戏 → HTML5 + Canvas
  │   └─ 其他 → Godot / Ren'Py
  │
  ├─ 需要美术素材?
  │   └─ agnes-image-gen 生成角色/物品/场景图
  │
  ├─ 需要配音?
  │   └─ voice-audio 生成配音脚本
  │
  └─ 生成代码 → 自动检查 → 输出完整Mod文件夹
```

---

_版本: v1.0 (2026-07-02) — 专注DST饥荒Mod + 通用游戏开发辅助_
