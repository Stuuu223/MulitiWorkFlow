# 统一项目生成框架使用指南

**版本**: 2.0.0
**创建时间**: 2026-01-31

---

## 一、框架概述

统一项目生成框架是一个整合了网文平台生成器和信息发布平台生成器的统一工具，提供一致的配置接口和命令行操作方式。

### 1.1 核心组件

| 组件 | 说明 |
|------|------|
| `unified_generator.py` | 核心框架代码 |
| `generators.py` | 具体生成器实现 |
| `ConfigManager` | 配置管理器 |
| `TemplateEngine` | 模板引擎 |
| `GeneratorFactory` | 生成器工厂 |

### 1.2 支持的项目类型

| 类型 | 说明 | 生成器类 |
|------|------|----------|
| `wenwen` | 网文平台（网络表演） | `WenWenPlatformGenerator` |
| `info` | 信息发布平台 | `InfoPlatformGenerator` |

---

## 二、配置文件格式

### 2.1 通用配置结构

```json
{
  "project_type": "wenwen|info",
  "output_dir": "./output",
  "timestamp": "2026-01-31T00:00:00Z",
  
  "company": {
    "name": "公司名称",
    "icp_number": "备案号",
    "icp_url": "https://beian.miit.gov.cn/",
    "address": "公司地址",
    "phone": "联系电话",
    "email": "电子邮箱"
  },
  
  "website": {
    "title": "网站标题",
    "keywords": "关键词",
    "description": "网站描述",
    "language": "zh-CN",
    "encoding": "UTF-8"
  }
}
```

### 2.2 网文平台专用配置

```json
{
  "wenwen_config": {
    "content_type": "网络表演",
    "video_source_dir": "./videos",
    "welcome_message": "欢迎语",
    "carousel": [...],
    "features": [...],
    "pages": ["index", "login", "register", ...]
  }
}
```

### 2.3 信息发布平台专用配置

```json
{
  "info_config": {
    "database": {
      "host": "localhost",
      "name": "bwicp",
      "user": "root",
      "password": "",
      "charset": "utf8mb4"
    },
    "pricing": {
      "info_publish_price": 4.98,
      "info_upgrade_list_price": 30,
      "info_upgrade_index_price": 30,
      "member_discount_rate": 0.8
    },
    "upload": {
      "max_file_size": 5242880,
      "allowed_types": ["jpg", "jpeg", "png", "gif"]
    },
    "pagination": {
      "page_size": 20
    }
  }
}
```

---

## 三、使用方法

### 3.1 命令行参数

```bash
python unified_generator.py [配置文件] [选项]
```

| 参数 | 说明 | 必需 |
|------|------|------|
| `config` | 配置文件路径 | 是 |
| `-o, --output` | 输出目录 | 否（默认：./output） |
| `-t, --type` | 项目类型 | 否（自动从配置读取） |
| `--validate-only` | 仅验证配置 | 否 |
| `--list-types` | 列出支持的项目类型 | 否 |

### 3.2 使用示例

#### 示例1：生成网文平台

```bash
cd E:\MulitiWorkFlow\01_数字资产库\代码模板库\生成器
python unified_generator.py example_wenwen_config.json -o ./output/wenwen_demo
```

#### 示例2：生成信息发布平台

```bash
cd E:\MulitiWorkFlow\01_数字资产库\代码模板库\生成器
python unified_generator.py example_info_config.json -o ./output/info_demo
```

#### 示例3：仅验证配置

```bash
python unified_generator.py config.json --validate-only
```

#### 示例4：列出支持的项目类型

```bash
python unified_generator.py --list-types
```

---

## 四、架构设计

### 4.1 类图关系

```
┌─────────────────────┐
│   BaseGenerator     │ (抽象基类)
│   + validate_config()│
│   + prepare_resources()│
│   + generate()       │
│   + get_report()     │
└──────────┬──────────┘
           │
    ┌──────┴──────┐
    │             │
┌───▼─────┐  ┌───▼──────────┐
│WenWen   │  │Info         │
│Platform │  │Platform     │
│Generator│  │Generator    │
└─────────┘  └─────────────┘
```

### 4.2 工作流程

```
1. 加载配置文件 (ConfigManager)
   ↓
2. 验证配置 (ConfigValidator)
   ↓
3. 创建生成器实例 (GeneratorFactory)
   ↓
4. 准备资源文件 (BaseGenerator.prepare_resources)
   ↓
5. 生成项目 (BaseGenerator.generate)
   ↓
6. 输出报告 (BaseGenerator.get_report)
```

---

## 五、生成器接口

### 5.1 BaseGenerator（抽象基类）

```python
class BaseGenerator(ABC):
    def __init__(self):
        self.config_manager = None
        self.template_engine = TemplateEngine()
        self.project_path = None
    
    @abstractmethod
    def validate_config(self, config: dict) -> bool:
        """验证配置"""
        pass
    
    @abstractmethod
    def prepare_resources(self, config: dict) -> None:
        """准备资源文件"""
        pass
    
    @abstractmethod
    def generate(self, config: dict, output_dir: str) -> dict:
        """生成项目"""
        pass
    
    @abstractmethod
    def get_report(self) -> str:
        """获取生成报告"""
        pass
```

### 5.2 WenWenPlatformGenerator

**功能**：生成网文平台（网络表演资质申请网站）

**生成文件**：
- 9个HTML页面（index, login, register, service-agreement, privacy-policy, dispute-resolution, minor-protection, recharge-center, admin）
- styles.css（样式文件）
- script.js（脚本文件）
- carousel_theme.css（轮播图主题）
- logo.png 和 favicon.ico（占位符）
- 视频文件（从video_source_dir复制）

**配置要求**：
- `company` - 公司信息（必需）
- `wenwen_config` - 网文平台配置（必需）
  - `content_type` - 内容类型
  - `video_source_dir` - 视频源目录（可选）
  - `pages` - 要生成的页面列表（可选）

### 5.3 InfoPlatformGenerator

**功能**：生成信息发布平台（PHP + MySQL）

**生成文件**：
- config.php（配置文件）
- PHP页面（index, list, info, login, register, user, publish, logout, about）
- includes/functions.php（函数库）
- scticp.sql（数据库结构）
- assets/css/style.css（样式文件）
- assets/js/main.js（脚本文件）
- logo.png 和 favicon.ico（占位符）

**配置要求**：
- `company` - 公司信息（必需）
- `info_config` - 信息发布平台配置（必需）
  - `database` - 数据库配置（必需）
  - `pricing` - 收费配置（可选）
  - `upload` - 上传配置（可选）
  - `pagination` - 分页配置（可选）

---

## 六、扩展指南

### 6.1 添加新的生成器

**步骤1：创建生成器类**

```python
from unified_generator import BaseGenerator, GeneratorFactory

class MyProjectGenerator(BaseGenerator):
    """我的项目生成器"""
    
    def validate_config(self, config: dict) -> bool:
        """验证配置"""
        # 实现验证逻辑
        return True
    
    def prepare_resources(self, config: dict) -> None:
        """准备资源文件"""
        # 实现资源准备逻辑
        pass
    
    def generate(self, config: dict, output_dir: str) -> dict:
        """生成项目"""
        # 实现生成逻辑
        return {'files': [], 'errors': []}
    
    def get_report(self) -> str:
        """获取生成报告"""
        # 返回报告内容
        return "生成报告"
```

**步骤2：注册到工厂**

```python
GeneratorFactory.register('myproject', MyProjectGenerator)
```

**步骤3：创建配置文件**

```json
{
  "project_type": "myproject",
  "company": {...},
  "myproject_config": {...}
}
```

**步骤4：使用**

```bash
python unified_generator.py myproject_config.json
```

---

## 七、常见问题

### Q1: 生成的文件不完整？

A: 框架会生成HTML/PHP框架文件和占位符文件，完整的样式、脚本等资源需要从已完成项目复制。参考生成报告中的"注意事项"部分。

### Q2: 如何添加视频文件？

A: 在配置文件中设置 `wenwen_config.video_source_dir` 为视频文件的目录路径。框架会自动复制所有.mp4文件到输出目录。

### Q3: 数据库如何配置？

A: 生成器会生成 `scticp.sql` 文件，使用以下命令导入：
```bash
mysql -u root -p bwicp < scticp.sql
```

### Q4: 如何自定义模板？

A: 修改生成器类中的 `_generate_xxx()` 方法，或者创建模板目录并使用 `TemplateEngine` 加载模板文件。

### Q5: 验证配置失败怎么办？

A: 检查配置文件格式是否正确，确保所有必填字段都已填写。使用 `--validate-only` 参数可以仅验证配置而不生成项目。

---

## 八、文件清单

```
01_数字资产库/代码模板库/生成器/
├── unified_generator.py      # 核心框架代码
├── generators.py              # 具体生成器实现
├── 网文平台生成器.py         # 旧版生成器（保留）
├── 信息发布平台生成器.py      # 旧版生成器（保留）
├── example_wenwen_config.json # 网文平台示例配置
├── example_info_config.json   # 信息发布平台示例配置（待创建）
├── README.md                  # 旧版使用说明
└── UNIFIED_GENERATOR_README.md # 本文档
```

---

## 九、版本历史

| 版本 | 日期 | 说明 |
|------|------|------|
| 1.0.0 | 2026-01-31 上午 | 创建原始生成器 |
| 2.0.0 | 2026-01-31 下午 | 创建统一项目生成框架 |

---

## 十、联系方式

如有问题，请查看各生成器的完成报告文件。

---

**最后更新**: 2026-01-31
**维护者**: iFlow CLI