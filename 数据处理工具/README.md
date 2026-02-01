# 数据处理工具使用说明

本工具用于清洗数据、替换公司信息、验证数据完整性、以及网站套皮自动化。

---

## 📦 工具清单

| 工具 | 功能 | 状态 |
|------|------|------|
| `reskin_tool.py` | 网站套皮自动化 | ✅ 已完成 |
| `replace-company.py` | 替换公司信息 | ✅ 已完成 |
| `clean-data.py` | 清洗数据 | ✅ 已完成 |
| `validate-data.py` | 验证数据 | ✅ 已完成 |

---

## 🚀 网站套皮工具 (reskin_tool.py)

### 功能说明

自动完成网站套皮的所有操作，包括：
- 替换 Logo 和 Favicon
- 更新主站配置文件
- 更新数据库配置文件
- 更新 SQL 数据库文件中的公司信息
- 生成套皮完成报告

### 使用方法

**命令**：
```bash
cd E:\MulitiWorkFlow\数据处理工具
python reskin_tool.py <config_file>
```

**配置文件格式** (`xingsongmeng_config.json`)：
```json
{
  "source_dir": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI",
  "target_dir": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司/xingsongmeng.top",
  "company": {
    "name": "南京星颂梦网络科技有限公司",
    "icp_number": "苏ICP备2026004872号-1",
    "icp_url": "https://beian.miit.gov.cn/",
    "address": "南京市江宁区沧波门北街99号2幢904室",
    "phone": "13242251671",
    "email": "13242251671@163.com"
  },
  "domain": "xingsongmeng.top",
  "icp_db_name": "xingsongmeng_icp",
  "edi_db_name": "xingsongmeng_edi",
  "icp_db_user": "xingsongmeng_icp",
  "icp_db_pass": "Bt.net22#",
  "edi_db_user": "xingsongmeng_edi",
  "edi_db_pass": "Bt.net22#",
  "logo_path": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI/logo.png",
  "favicon_path": "E:/MulitiWorkFlow/companyProjects/开发中/南京星颂梦网络科技有限公司表演网文ICPEDI/ICPEDI/favicon.ico"
}
```

### 重要说明

⚠️ **时间戳处理**：
- 本工具**不再更新数据库时间戳**
- 复杂的数据更新逻辑容易将时间戳错误插入到其他字段，导致数据破坏
- 如需更新时间戳，请在部署后执行 `site/data/update_timestamps.php` 脚本

⚠️ **旧公司名称替换**：
- 工具会自动替换以下旧公司名称：
  - 南京时势斯讯网络科技有限公司
  - 南京三三信息技术有限公司
  - 南京三三信息科技有限公司
  - 四川千路文化传媒有限公司
  - 千路传媒
- 如需添加更多旧公司名称，请修改 `reskin_tool.py` 中的 `old_company_names` 列表

### 示例

```bash
# 创建示例配置
python reskin_tool.py --test

# 执行套皮
python reskin_tool.py xingsongmeng_config.json
```

### 输出示例

```
🚀 开始套皮操作...
📁 源项目: E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司表演网文ICPEDI\ICPEDI
📁 目标项目: E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司\xingsongmeng.top
🏢 公司: 南京星颂梦网络科技有限公司
🌐 域名: xingsongmeng.top
✅ Logo已替换（根目录）
✅ Logo已替换（site目录）
✅ Logo已替换（site/shop目录）
✅ Favicon已替换（根目录）
✅ Favicon已替换（site目录）
✅ Favicon已替换（site/shop目录）
✅ 主站配置文件已更新
✅ 主站数据库配置文件已更新
✅ 商城配置文件已更新
✅ ICP数据库已更新
✅ EDI数据库已更新
⚠️ 时间戳未更新（使用原数据时间戳）
💡 如需更新时间戳，请在部署后执行 PHP 脚本: data/update_timestamps.php
✅ 套皮操作完成！
```

---

## 🚀 替换公司信息 (replace-company.py)

批量替换数据中的公司名称、联系方式等信息。

**命令**：
```bash
cd E:\MulitiWorkFlow\数据处理工具
python replace-company.py <company_config> <input_file_or_dir> [output_file_or_dir]
```

**配置文件格式** (`company.json`)：
```json
{
  "company_name": "目标公司名称",
  "old_companies": ["旧公司1", "旧公司2"],
  "contact_name": "联系人姓名",
  "contact_phone": "联系电话",
  "contact_email": "电子邮箱",
  "address": "公司地址"
}
```

**示例**：
```bash
# 处理单个文件
python replace-company.py company.json data.json output.json

# 批量处理目录
python replace-company.py company.json ./data ./output
```

**替换规则**：
- 公司名称：将所有旧公司名称替换为目标公司名称
- 联系人：替换"联系人："后的内容
- 电话号码：替换手机号和座机号
- 邮箱：替换邮箱地址

---

### 2. 清洗数据

清洗采集的数据，移除HTML标签、敏感内容、无效URL等。

**命令**：
```bash
cd E:\MulitiWorkFlow\数据处理工具
python clean-data.py <input_file> <output_file> [config_file]
```

**配置文件格式** (`config.json`)：
```json
{
  "sensitive_words": ["诈骗", "赌博", "色情", "暴力"],
  "blocked_domains": ["example.com", "test.com"]
}
```

**示例**：
```bash
# 使用默认配置清洗
python clean-data.py raw_data.json cleaned_data.json

# 使用自定义配置清洗
python clean-data.py raw_data.json cleaned_data.json config.json
```

**清洗内容**：
- 移除HTML标签
- 移除敏感内容
- 移除被屏蔽域名的URL
- 清洗电话号码格式
- 清洗邮箱地址
- 移除多余空白

---

### 3. 验证数据

验证数据完整性和格式正确性。

**命令**：
```bash
cd E:\MulitiWorkFlow\数据处理工具
python validate-data.py <data_file> [report_file]
```

**示例**：
```bash
# 验证数据
python validate-data.py cleaned_data.json

# 验证并生成报告
python validate-data.py cleaned_data.json validation_report.json
```

**验证内容**：
- 必填字段检查（title, content）
- 字段类型检查
- 字段格式检查（phone, email, url）
- 字段长度检查
- 敏感内容检查

---

## 🎯 完整工作流程

### ICP信息平台数据处理流程

```
1. 采集数据
   ↓
2. 清洗数据
   ↓
3. 替换公司信息
   ↓
4. 验证数据
   ↓
5. 导入数据库
```

### 示例：处理猪八戒采集的数据

```bash
# 1. 清洗原始数据
cd E:\MulitiWorkFlow\数据处理工具
python clean-data.py raw_data/zbj_data.json cleaned/zbj_cleaned.json

# 2. 替换公司信息
python replace-company.py company_config.json cleaned/zbj_cleaned.json processed/zbj_final.json

# 3. 验证数据
python validate-data.py processed/zbj_final.json reports/zbj_validation.json

# 4. 导入数据库
mysql -u root -p bwicp < zbj_data.sql
```

---

## 📊 数据格式说明

### 输入数据格式 (`data.json`)

**单条记录**：
```json
{
  "title": "项目标题",
  "content": "项目详细内容",
  "phone": "13800138000",
  "email": "contact@example.com",
  "address": "公司地址",
  "url": "https://example.com",
  "image_url": "https://example.com/image.jpg"
}
```

**多条记录**：
```json
[
  {
    "title": "项目1",
    "content": "内容1",
    "phone": "13800138000"
  },
  {
    "title": "项目2",
    "content": "内容2",
    "phone": "13800138001"
  }
]
```

### 输出验证报告格式 (`validation_report.json`)

```json
{
  "summary": {
    "total": 100,
    "valid": 95,
    "invalid": 5,
    "valid_rate": "95.00%"
  },
  "issues": [
    {
      "index": 0,
      "issues": [
        "缺少必填字段: content",
        "无效的电话号码"
      ],
      "record": {...}
    }
  ]
}
```

---

## ⚙️ 配置选项

### reskin_tool.py 配置

| 字段 | 类型 | 说明 | 必填 |
|------|------|------|------|
| source_dir | string | 源项目目录 | 是 |
| target_dir | string | 目标项目目录 | 是 |
| company.name | string | 公司名称 | 是 |
| company.icp_number | string | 备案号 | 是 |
| company.address | string | 公司地址 | 是 |
| company.phone | string | 电话 | 是 |
| company.email | string | 邮箱 | 是 |
| domain | string | 域名 | 是 |
| icp_db_name | string | ICP数据库名称 | 是 |
| edi_db_name | string | EDI数据库名称 | 是 |
| icp_db_user | string | ICP数据库用户名 | 是 |
| icp_db_pass | string | ICP数据库密码 | 是 |
| edi_db_user | string | EDI数据库用户名 | 是 |
| edi_db_pass | string | EDI数据库密码 | 是 |
| logo_path | string | Logo文件路径 | 否 |
| favicon_path | string | Favicon文件路径 | 否 |

### replace-company.py 配置

| 字段 | 类型 | 说明 | 必填 |
|------|------|------|------|
| company_name | string | 目标公司名称 | 是 |
| old_companies | array | 旧公司名称列表 | 是 |
| contact_name | string | 联系人姓名 | 否 |
| contact_phone | string | 联系电话 | 否 |
| contact_email | string | 电子邮箱 | 否 |
| address | string | 公司地址 | 否 |

### clean-data.py 配置

| 字段 | 类型 | 说明 | 必填 |
|------|------|------|------|
| sensitive_words | array | 敏感词列表 | 否 |
| blocked_domains | array | 被屏蔽域名列表 | 否 |

---

## 🔍 字段说明

### 默认验证模式

| 字段 | 类型 | 必填 | 格式验证 | 说明 |
|------|------|------|----------|------|
| title | string | 是 | - | 标题，最长100字符 |
| content | string | 是 | - | 内容，最少10字符 |
| phone | string | 否 | 手机/座机 | 电话号码 |
| email | string | 否 | 邮箱格式 | 电子邮箱 |
| address | string | 否 | - | 地址 |
| url | string | 否 | URL格式 | 网址 |
| image_url | string | 否 | URL格式 | 图片地址 |

---

## ⚠️ 注意事项

### 网站套皮工具

1. **数据库备份**
   - 在执行套皮前务必备份原始数据库
   - 确保可以回滚到原始状态

2. **旧公司名称替换**
   - 工具默认替换5个常见旧公司名称
   - 如遇其他旧公司名称，请修改 `reskin_tool.py` 中的 `old_company_names` 列表
   - 建议在套皮后手动检查 SQL 文件，确认所有旧公司名称已替换

3. **时间戳处理**
   - 工具**不再更新数据库时间戳**
   - 避免因复杂的数据更新逻辑导致数据破坏
   - 如需更新时间戳，请使用 `site/data/update_timestamps.php` 脚本

4. **部署验证**
   - 套皮完成后建议在本地测试所有功能
   - 检查所有页面是否显示正确的公司信息
   - 验证数据库连接是否正常

### 数据处理工具

1. **数据备份**
   - 处理前务必备份原始数据
   - 使用不同的输出目录

2. **批量处理**
   - 处理大量数据时注意性能
   - 可以分批次处理

3. **字符编码**
   - 所有文件使用UTF-8编码
   - 确保中文字符正确处理

4. **数据完整性**
   - 验证数据后再导入数据库
   - 修复所有验证问题

---

## 🐛 常见问题

### 网站套皮工具相关

#### Q1: 套皮后网站仍显示旧公司名称
A: 检查：
- SQL 文件中是否还有旧公司名称（使用搜索功能查找）
- 配置文件中的 `old_company_names` 是否包含所有旧公司名称
- 是否有页面缓存，尝试清除缓存
- 检查 PHP 代码中是否硬编码了公司信息

#### Q2: 数据库导入失败，提示字段类型错误
A: 可能原因：
- `dsc_users` 表的 `user_id` 字段类型问题（mediumint 改为 int）
- SQL 文件中有错误的 decimal 定义（如 decimal(10,1769562000)）
- 检查并修复 SQL 文件中的字段定义

#### Q3: 为什么不更新时间戳？
A: 原因：
- 复杂的数据更新逻辑容易出错
- 可能将时间戳错误插入到其他字段（如 money_paid 变成 1769563800.00）
- 建议使用 PHP 脚本在部署后更新时间戳

#### Q4: 部署后如何更新时间戳？
A: 执行：
```bash
cd site/data
php update_timestamps.php
```

### 数据处理工具相关

#### Q1: 替换公司信息后，发现还有旧公司名称
A: 检查：
- `old_companies` 是否包含所有旧公司名称
- 是否有大小写不同的变体
- 添加所有可能的变体到配置

### Q2: 清洗后内容为空
A: 可能原因：
- 原始内容全是HTML标签
- 内容包含敏感词被移除
- 检查原始数据是否有效

### Q3: 验证提示"无效的电话号码"
A: 检查格式：
- 手机号：1开头，11位数字
- 座机号：0开头，区号-号码格式
- 可以手动修正数据

### Q4: 批量处理目录时报错
A: 检查：
- 输入目录是否存在
- 是否有读写权限
- 文件格式是否正确

---

## 📝 使用示例

### 示例1：处理ICP平台数据

```bash
# 1. 创建公司配置
cat > company.json << EOF
{
  "company_name": "海南资享荟文化传媒有限公司",
  "old_companies": ["旧公司A", "旧公司B"],
  "contact_name": "张三",
  "contact_phone": "18927551854",
  "contact_email": "18927551854@163.com",
  "address": "海南省陵水黎族自治县英州镇乐活大道1号"
}
EOF

# 2. 清洗数据
python clean-data.py raw_data.json cleaned_data.json

# 3. 替换公司信息
python replace-company.py company.json cleaned_data.json final_data.json

# 4. 验证数据
python validate-data.py final_data.json report.json
```

### 示例2：批量处理多个文件

```bash
# 批量替换公司信息
python replace-company.py company.json ./raw_data ./processed_data

# 验证所有文件
for file in ./processed_data/*.json; do
    python validate-data.py "$file" "./reports/$(basename $file .json)_report.json"
done
```

---

## 📊 输出示例

### 替换公司信息输出
```
🚀 开始处理目录: ./raw_data
✅ 处理完成: ./raw_data/data1.json -> ./processed_data/data1.json
✅ 处理完成: ./raw_data/data2.json -> ./processed_data/data2.json
...
✅ 共处理 10 个文件
   - 输出目录: E:\MulitiWorkFlow\数据处理工具\processed_data
```

### 清洗数据输出
```
✅ 清洗完成: raw_data.json -> cleaned_data.json
   - 总记录: 100
   - 有效记录: 95
   - 问题记录: 5
```

### 验证数据输出
```
📊 验证结果:
   - 总记录: 100
   - 有效记录: 98
   - 问题记录: 2

❌ 发现问题:

记录 #5:
  - 缺少必填字段: content
  - 字段格式错误: phone = 12345

记录 #10:
  - 字段格式错误: email = invalid-email

✅ 验证报告已保存: E:\MulitiWorkFlow\数据处理工具\validation_report.json
```

---

## 📝 更新日志

### 2026-02-01
- ✅ 修复 reskin_tool.py：移除时间戳更新逻辑，避免数据破坏
- ✅ 增强 reskin_tool.py：增加5个常见旧公司名称替换
- ✅ 更新文档：添加套皮工具使用说明和注意事项

### 2026-01-31
- ✅ 创建reskin_tool.py
- ✅ 创建replace-company.py
- ✅ 创建clean-data.py
- ✅ 创建validate-data.py
- ✅ 支持批量处理目录
- ✅ 支持数据验证和报告生成

---

## 📞 联系方式

如有问题，请查看开发进度文档或联系开发人员。