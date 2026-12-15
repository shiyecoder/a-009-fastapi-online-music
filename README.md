# 基于fastapi+vue的在线音乐网站

**项目编号** `A-009`  
**技术栈** Vue

需要源码、SQL 或配套资料，请通过[领取说明](https://github.com/shiyecoder/project-showcase/blob/main/GET-PROJECT.md)里的微信或抖音联系，发送「领取项目 A-009，基于fastapi+vue的在线音乐网站」。具体材料以回复为准。

## 项目简介

本项目是一个基于 FastAPI（后端）+ Vue3（前端）+ MySQL（数据库）实现的在线音乐网站系统。系统分为前台用户端和后台管理端两部分，前台供用户浏览、试听、收藏、评论音乐。后台供管理员管理用户、歌曲、歌单、分类、评论等数据。

为管理员提供线路、公共等后台管理能力，保证基础数据可维护、业务记录可追溯。

#### 适用角色

- **超级管理员（admin）**　拥有所有权限。
- **普通管理员（manager）**　拥有部分管理权限。
- **普通用户（user）**　前台用户，注册即拥有。

#### 核心功能

**前台（用户端）**

- **首页**　轮播图、热门推荐、新碟上架、推荐歌单、入驻歌手等模块（参考网易云首页布局）。
- **登录 / 注册**　账号密码登录、注册新用户，样式精美，带主题背景图。
- **歌曲列表**　按分类筛选、关键词搜索、分页展示。
- **歌曲详情 / 在线播放**　底部播放器播放，支持播放/暂停/下一首/上一首/进度条/音量。
- **歌单列表 / 歌单详情**　浏览歌单、进入查看歌单内歌曲。
- **歌手列表 / 歌手详情**　浏览歌手、查看歌手作品。
- 修改个人资料（昵称、性别、生日、签名等）。
- 上传头像（上传后右上角同步显示）。

**后台（管理端）**

- 用户总数 / 歌曲总数 / 歌单总数 / 评论总数（数字卡片）。
- **用户管理**　列表（搜索 + 分页）、新增、编辑、删除、启用/禁用。
- **歌手管理**　列表 + 增删改查 + 头像上传。
- **分类管理**　歌曲分类（华语、流行、摇滚、民谣、电子等）。
- **歌曲管理**　增删改查、上传封面、上传音频文件。
- **歌单管理**　增删改查、封面上传、向歌单中添加 / 移除歌曲。
- **评论管理**　列表查看、删除违规评论。
- **轮播图管理**　首页轮播图增删改查、图片上传。
- **菜单管理（隐藏）**　菜单的增删改查。
- **角色管理**　角色增删改查 + 为角色分配菜单（菜单管理选项在分配中隐藏）。
- 修改个人资料、修改密码、上传头像。

- **界面采用经典后台三栏结构**　顶部栏（系统名称 + 当前用户 + 退出） + 左侧菜单（按模块折叠） + 右侧内容区（路由视图）。菜单项与路由表一一对应，登录后按角色加载。

- **展示列**　用户名 / 密码 / 昵称 / 头像 / 性别 / birthday / signature / 手机号。

该模块的接口由框架路由直接映射到处理函数，核心逻辑集中在服务端对数据表的读写与参数校验上。请求参数与返回结构遵循第 2 章 3.4 节的统一约定。

- **越权防护**　查询与修改操作均带当前登录用户 ID 作为条件，防止通过改 URL 参数访问他人数据。

**性能优化**

- **分页查询**　列表接口统一使用分页参数（pageNum / pageSize），数据库层 LIMIT，避免全表返回。
- **索引**　主键与常用查询字段（如 sys_role、sys_menu、sys_role_menu）建立索引，13 张表带显式索引定义。
- **静态资源**　图片统一存放于 uploads / static 目录，由服务端直接返回，避免重复读写数据库。
- **连接池**　数据库连接由框架连接池统一管理（SQLAlchemy Pool），避免每次请求新建连接。

#### 系统设计

每个表至少 10 条测试数据，create_time 分布在最近 30 天内，不集中在同一天。

请求自上而下穿过各层，返回值再自下而上封装。登录态校验通过装饰器注入到每个接口函数上。

## 界面截图

[![演示视频 00:09](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/01.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/01.jpg)
[![项目界面 2](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/02.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/02.jpg)

[![项目界面 3](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/03.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/03.jpg)
[![项目界面 4](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/04.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/04.jpg)

[![项目界面 5](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/05.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/05.jpg)
[![项目界面 6](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/06.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/06.jpg)

[![项目界面 7](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/07.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/07.jpg)
[![项目界面 8](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/08.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/08.jpg)

[![项目界面 9](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/09.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/09.jpg)
[![项目界面 10](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/10.jpg)](https://raw.githubusercontent.com/shiyecoder/project-showcase/965c34cdbc9e1cb0724103329bc70dbc7bf74ff9/assets/project-details/a-009/10.jpg)

图片来自项目原始截图、演示视频截帧。

### 演示视频

原项目包含演示视频。联系时发送「领取项目 A-009」，可一并询问对应视频。

[返回项目总目录](https://github.com/shiyecoder/project-showcase)
