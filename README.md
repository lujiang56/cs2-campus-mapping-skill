# CS2 Campus Mapping Skill

用照片、平面图和口述路线，协助 Codex 制作可步行的 CS2 校园地图。

这套方法来自广雅中学校园漫游地图的迭代。一次修改中，两侧走廊都能顺利走通，校友却指出球场一侧其实只有窗户。这个例子改变了建模顺序。先记录人从哪边进、在哪里转弯、站在楼梯口能看到什么，再决定墙、门、楼梯和碰撞的位置。

## 能做什么

- 对齐图纸、航拍图与游戏坐标，保留已确认的地标。
- 从房间关系和行走路线推导建筑布局，让可见模型和碰撞共用尺寸。
- 处理门框卡人、楼梯净空、灯板不照路、步道被树挡住等问题。
- 追踪预览、模型、地图编译与发布包之间的依赖，说明实际验收范围。

## 安装与使用

将 [cs2-campus-mapping](skills/cs2-campus-mapping) 整个目录复制到 Codex 的 skills 目录，默认位置为 `~/.codex/skills/`。最终路径应为 `~/.codex/skills/cs2-campus-mapping/SKILL.md`。打开新会话后可这样使用。

> 用 $cs2-campus-mapping 根据附图调整教学楼。从球场侧进楼，上楼后只能走到能看见校门的一侧。保留中轴和已确认的入口。完成编译后由我自行验收。

> 用 $cs2-campus-mapping 将新平面图对齐现有校园。只确定新馆位置和入口，说明定位误差与仍需确认的部分。

## 资源

- [Skill 主文件](skills/cs2-campus-mapping/SKILL.md)
- [建图案例与判断方法](skills/cs2-campus-mapping/references/field-notes.md)
- [坐标换算示例](skills/cs2-campus-mapping/references/coordinates.md)
- [构建、排错与交付](skills/cs2-campus-mapping/references/build.md)

坐标工具只需 Python 3.9+。制作与编译地图还需自己的地图工程、素材和 CS2 Workshop Tools。仓库提供技能与工具，游戏地图和照片由使用者自行准备。
