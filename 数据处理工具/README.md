# 数据处理工具使用说明

本工具用于清洗数据、替换公司信息、验证数据完整性。

---

## 📦 工具清单

| 工具 | 功能 | 状态 |
|------|------|------|
| `replace-company.py` | 替换公司信息 | ✅ 已完成 |
| `clean-data.py` | 清洗数据 | ✅ 已完成 |
| `validate-data.py` | 验证数据 | ✅ 已完成 |

---

## 🚀 使用方法

### 1. 替换公司信息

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

### Q1: 替换公司信息后，发现还有旧公司名称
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

### 2026-01-31
- ✅ 创建replace-company.py
- ✅ 创建clean-data.py
- ✅ 创建validate-data.py
- ✅ 支持批量处理目录
- ✅ 支持数据验证和报告生成

---

## 📞 联系方式

如有问题，请查看开发进度文档或联系开发人员。