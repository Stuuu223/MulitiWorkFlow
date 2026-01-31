# 项目生成器使用说明

本目录包含两个自动化项目生成器，用于快速搭建网文平台和信息发布平台。

---

## 一、网文平台生成器

### 功能
自动生成完整的网络表演/网文资质申请网站（HTML5 + CSS3 + JavaScript）

### 使用方法

#### 1. 创建配置文件 `wenwen_config.json`
```json
{
  "company_name": "南京星颂梦网络科技有限公司",
  "icp_number": "苏ICP备2026004872号-2",
  "address": "南京市江宁区沧波门北街99号2幢904室",
  "phone": "13242251671",
  "email": "13242251671@163.com",
  "content_type": "网络表演",
  "theme": "蓝紫渐变",
  "welcome_message": "欣赏精彩表演艺术，感受传统文化魅力",
  "carousel_title_2": "传承传统音乐文化",
  "carousel_message_2": "手风琴、芦笙、葫芦丝等精彩表演",
  "carousel_title_3": "专业演奏家倾情演绎",
  "carousel_message_3": "精彩作品展示"
}
```

#### 2. 运行生成器
```bash
cd E:\MulitiWorkFlow\01_数字资产库\代码模板库\生成器
python 网文平台生成器.py wenwen_config.json output_path video_source_dir
```

#### 3. 参数说明
- `wenwen_config.json` - 配置文件路径（必需）
- `output_path` - 输出目录（可选，默认为 `output`）
- `video_source_dir` - 视频源目录（可选，包含MP4文件的文件夹）

#### 4. 生成文件
- ✅ 9个HTML页面（index.html, login.html, register.html等）
- ✅ logo.png 和 favicon.ico 占位符
- ✅ 网站搭建完成报告.md

#### 5. 手动补充
生成后需要从已完成的复制以下文件：
- `styles.css` - 样式文件
- `script.js` - JavaScript文件
- `logo.png` - Logo图片
- `favicon.ico` - 网站图标

---

## 二、信息发布平台生成器

### 功能
基于MySQL数据库结构自动生成信息发布平台（PHP + MySQL）

### 使用方法

#### 1. 创建配置文件 `info_config.json`
```json
{
  "db_host": "localhost",
  "db_name": "bwicp",
  "db_user": "root",
  "db_pass": "your_password",
  "site_name": "信息发布平台",
  "site_url": "http://localhost",
  "site_title": "信息发布平台",
  "site_keywords": "信息发布,分类信息",
  "site_description": "专业信息发布平台",
  "company_name": "海南资享荟文化传媒有限公司",
  "icp_number": "琼ICP备2026001604号-1",
  "address": "海南省陵水黎族自治县英州镇乐活大道1号清水湾国际信息产业园2-A幢2A-1-217号",
  "phone": "18927551854",
  "email": "18927551854@163.com",
  "info_publish_price": 4.98,
  "info_upgrade_list_price": 30,
  "info_upgrade_index_price": 30,
  "member_discount_rate": 0.8,
  "page_size": 20,
  "max_file_size": 5242880
}
```

#### 2. 运行生成器
```bash
cd E:\MulitiWorkFlow\01_数字资产库\代码模板库\生成器
python 信息发布平台生成器.py info_config.json output_path
```

#### 3. 参数说明
- `info_config.json` - 配置文件路径（必需）
- `output_path` - 输出目录（可选，默认为 `output`）

#### 4. 生成文件
- ✅ config.php - 数据库配置文件
- ✅ includes/functions.php - 通用函数库
- ✅ index.php - 主页
- ✅ list.php - 列表页
- ✅ info.php - 详情页
- ✅ assets/, uploads/, sessions/ - 必要目录
- ✅ 信息发布平台完成报告.md

#### 5. 手动补充
生成后需要：
1. 从已完成的复制文件：
   - `assets/css/style.css`
   - `assets/js/main.js`
   - `logo.png`
   - `favicon.ico`
2. 复制数据库文件：
   - `scticp.sql` - 初始数据库结构
   - `update_config.sql` - 配置数据更新

#### 6. 部署步骤
```bash
# 1. 创建数据库
mysql -u root -p bwicp < scticp.sql

# 2. 导入配置数据
mysql -u root -p bwicp < update_config.sql

# 3. 配置Web服务器
# Apache/Nginx设置document_root指向项目目录

# 4. 设置权限
chmod 755 sessions
chmod 755 uploads
```

---

## 三、配置文件完整字段说明

### 网文平台配置字段
| 字段 | 类型 | 说明 | 必填 |
|------|------|------|------|
| company_name | string | 公司名称 | 是 |
| icp_number | string | 备案号 | 是 |
| address | string | 公司地址 | 是 |
| phone | string | 联系电话 | 是 |
| email | string | 电子邮箱 | 是 |
| content_type | string | 内容类型（如：网络表演） | 是 |
| theme | string | 主题（如：蓝紫渐变） | 否 |
| welcome_message | string | 欢迎语 | 否 |
| carousel_title_2 | string | 轮播图标题2 | 否 |
| carousel_message_2 | string | 轮播图消息2 | 否 |
| carousel_title_3 | string | 轮播图标题3 | 否 |
| carousel_message_3 | string | 轮播图消息3 | 否 |

### 信息发布平台配置字段
| 字段 | 类型 | 说明 | 必填 |
|------|------|------|------|
| db_host | string | 数据库主机 | 是 |
| db_name | string | 数据库名称 | 是 |
| db_user | string | 数据库用户 | 是 |
| db_pass | string | 数据库密码 | 是 |
| site_name | string | 网站名称 | 是 |
| site_url | string | 网站URL | 是 |
| site_title | string | 网站标题 | 是 |
| site_keywords | string | SEO关键词 | 是 |
| site_description | string | 网站描述 | 是 |
| company_name | string | 公司名称 | 是 |
| icp_number | string | 备案号 | 是 |
| address | string | 公司地址 | 是 |
| phone | string | 联系电话 | 是 |
| email | string | 电子邮箱 | 是 |
| info_publish_price | float | 信息发布价格 | 否 |
| info_upgrade_list_price | float | 列表置顶价格 | 否 |
| info_upgrade_index_price | float | 首页置顶价格 | 否 |
| member_discount_rate | float | 会员折扣率 | 否 |
| page_size | int | 分页大小 | 否 |
| max_file_size | int | 最大文件大小（字节）| 否 |

---

## 四、目录结构

```
01_数字资产库/
└── 代码模板库/
    └── 生成器/
        ├── 网文平台生成器.py
        ├── 信息发布平台生成器.py
        └── README.md
```

---

## 五、注意事项

1. **Python环境**
   - 需要Python 3.6+
   - Windows系统已安装Python 3.14.1

2. **文件编码**
   - 所有文件使用UTF-8编码
   - 支持中文字符

3. **手动补充文件**
   - 生成器只生成PHP/HTML框架文件
   - 需要从已完成项目复制样式、脚本、图标等文件

4. **数据库准备**
   - 信息发布平台需要提前准备好scticp.sql文件
   - 确保MySQL服务已启动

5. **测试建议**
   - 生成后先测试页面访问
   - 检查配置信息是否正确
   - 测试核心功能（注册、登录、发布等）

---

## 六、常见问题

### Q1: 生成器报错找不到模块？
A: 确保Python环境正确，使用Python 3.6+版本。

### Q2: 如何修改生成器的主题？
A: 修改配置文件中的`theme`字段，并复制对应主题的styles.css文件。

### Q3: 生成的PHP文件如何使用？
A: 需要配置PHP环境（Apache/Nginx + PHP），然后访问index.php。

### Q4: 数据库连接失败怎么办？
A: 检查config.php中的数据库配置，确保MySQL服务已启动。

### Q5: 如何批量生成多个项目？
A: 创建多个配置文件，循环调用生成器脚本即可。

---

## 七、扩展建议

### 1. 增加主题模板
- 创建不同的styles.css模板
- 在生成器中添加主题选择功能

### 2. 增加页面类型
- 在网文平台生成器中添加漫画阅读页面
- 在信息发布平台中添加用户中心页面

### 3. 集成自动化部署
- 添加Git提交功能
- 自动部署到测试服务器

### 4. 生成Docker配置
- 生成docker-compose.yml
- 一键启动开发环境

---

**更新时间**：2026年1月31日
**版本**：1.0.0
**维护者**：iFlow CLI