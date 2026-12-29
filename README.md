# 教务管理系统

[99源码网 · 项目介绍与原系统资料](https://ym.maptoface.com/archives/59063)

学生可查询课程、查看班级课表和成绩，教务人员维护教师、课程和选退课记录。前台和管理端是两个独立的 Vue 工程。

## 原系统运行截图

图片来自原项目的运行记录。公开仓库只提供空表结构，初始化后不会自动出现图中的业务数据。

**图 1　校园首页**

![校园首页](docs/1.jpg)

**图 2　课程类型与课程卡片**

![课程类型与课程卡片](docs/2.jpg)

**图 3　校园资讯**

![校园资讯](docs/3.jpg)

**图 4　教务管理工作台**

![教务管理工作台](docs/4.jpg)

## 架构与源码导航

[路由配置](dj2/urls.py) 将业务请求转到 [main 模块](main/urls.py)。[学生端](templates/front/package.json) 与 [管理端](templates/front/admin/package.json) 分别声明前端依赖。

### 关键数据关系

班级及课表对应 `banji`、`banjikebiao`，课程与选课申请对应 `kechengxinxi`、`xuankexinxi`，退课和成绩分别见 `tuikexinxi` 与 `xueshengchengji`。

## 在本地运行

原工程依赖 Django 2.0，建议在隔离的 Python 3.7、MySQL 5.7 和 Node.js 14 环境中复现。

### 1. 准备数据库

在 MySQL 客户端中使用独立的测试库，先将 SOURCE 后的路径替换为 [schema.sql](schema.sql) 的绝对路径。脚本共定义 17 张表。

~~~sql
CREATE DATABASE djangodx74b CHARACTER SET utf8mb4;
USE djangodx74b;
SOURCE D:/demo/course-affairs-django/schema.sql;
SHOW TABLES;
~~~

### 2. 配置与启动

在 [config.ini](config.ini) 中填写 sql 节的 user、passwd，保持库名不变。设置环境变量 DJANGO_SECRET_KEY。创建并激活 Python 虚拟环境后，在工程根目录执行以下命令。

~~~sh
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver 127.0.0.1:8080
~~~

另开两个终端，在 templates/front 和 templates/front/admin 中分别执行 npm install 和 npm run serve，使用不同的空闲端口。

### 3. 验证入口与排错

前端访问地址以 Vue CLI 输出为准。两端默认请求 `http://localhost:8080/djangodx74b/`，如需调整，请同时检查前台 config.js、后台 base.js 和代理配置。邮件和支付未提供凭据。

### 4. 业务验证建议

用虚构学生、班级和课程验证选课与退课。查询课表时检查班级关联字段。初始库没有默认用户，请按项目 users 表和登录实现准备测试账号。

## 适用范围

已核对源码入口、数据库表名和配图路径。以上为本地复现步骤，未完成整套系统的编译、数据库导入与联机测试。旧依赖及原有权限逻辑需要进一步审查，仅建议在隔离环境学习。请使用虚构数据，不要开放公网访问。

## 许可

自有代码使用 [MIT](LICENSE)。保留原作者注释，第三方库、界面组件与素材按各自许可使用。

## 本地配置补充

如需高德地图，在管理端构建前配置 `VUE_APP_AMAP_KEY`。百度地理编码从配置表读取密钥，源码不提供备用密钥。
