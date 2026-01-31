# AI快速启动指南

本文档供AI助手快速理解和使用项目工具链。

---

## 📁 项目结构

```
E:\MulitiWorkFlow\
├── 样式爬取工具/          # 样式爬取和主题生成
├── 数据处理工具/          # 数据清洗、替换、验证
├── 01_数字资产库/         # 代码模板和生成器
├── 02_工作流定义/         # 工作流文档
└── companyProjects/       # 项目文件
```

---

## 🎨 样式爬取工具

### 功能
从网站爬取CSS样式，提取配色方案，生成10种主题变体。

### 核心文件
- `crawl-style.py` - 爬取样式
- `generate-variants.py` - 生成主题变体
- `layout-variant-generator.py` - 生成布局变体（解决"看起来像同一个网站"问题）

### 使用方法

#### 1. 爬取样式
```bash
cd E:\MulitiWorkFlow\样式爬取工具
python crawl-style.py <URL> <输出目录>
```

#### 2. 生成颜色主题变体
```bash
python generate-variants.py <style_data.json> <输出目录>
```

#### 3. 生成布局变体（重要！）
```bash
python layout-variant-generator.py
```

**生成5种布局变体**：
- 变体1：网格布局 + 圆润深影 + 大气舒展 + 快速响应
- 变体2：卡片布局 + 方正浅影 + 紧凑精致 + 平滑缓慢
- 变体3：列表布局 + 极简无边 + 现代扁平 + 弹跳效果
- 变体4：瀑布流布局 + 创意多彩 + 大气舒展 + 快速响应
- 变体5：侧边栏布局 + 圆润深影 + 紧凑精致 + 平滑缓慢

#### 4. 应用主题和布局到项目
```bash
# 完整应用流程
$color = Get-Content './variants/颜色主题/theme-*.css' -Raw
$layout = Get-Content './layout_variants/variant-*.css' -Raw
$original = Get-Content '项目目录/styles.css' -Raw
Set-Content '项目目录/styles.css' -Value ($color + "`n`n" + $layout + "`n`n/* 原有样式 */`n`n" + $original)
```

### 可用主题
1. 原始配色
2. 暖色调
3. 冷色调
4. 明亮配色
5. 暗色配色
6. 蓝紫渐变
7. 青绿清新
8. 粉橙温暖
9. 蓝绿科技
10. 紫红浪漫

### 推荐网站
- https://www.mobanwang.com/ - 模板王
- https://www.sundan.com/ - 素设计
- https://www.bl.com/ - 站酷网
- http://mymoban.com/ - 我的模板

---

## 📥 数据处理工具

### 功能
清洗数据、替换公司信息、验证数据完整性。

### 核心文件
- `clean-data.py` - 清洗数据
- `replace-company.py` - 替换公司信息
- `validate-data.py` - 验证数据

### 使用方法

#### 1. 清洗数据
```bash
cd E:\MulitiWorkFlow\数据处理工具
python clean-data.py <输入文件> <输出文件> [配置文件]
```

**功能**：
- 移除HTML标签
- 移除敏感内容
- 清洗电话号码
- 清洗邮箱地址
- 移除无效URL

#### 2. 替换公司信息
```bash
python replace-company.py <公司配置> <输入文件/目录> <输出文件/目录>
```

**公司配置格式** (`company.json`)：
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

**功能**：
- 替换公司名称
- 替换联系人
- 替换电话号码
- 替换邮箱地址

#### 3. 验证数据
```bash
python validate-data.py <数据文件> [报告文件]
```

**验证内容**：
- 必填字段检查
- 字段类型检查
- 字段格式检查
- 敏感内容检查

---

## 🚀 完整工作流程

### 为新项目换主题
```bash
# 1. 爬取样式
cd E:\MulitiWorkFlow\样式爬取工具
python crawl-style.py https://www.mobanwang.com/ ./themes/new

# 2. 生成主题
python generate-variants.py ./themes/new/style_data.json ./variants/new

# 3. 应用主题
$theme = Get-Content './variants/new/theme-青绿清新.css' -Raw
$original = Get-Content '项目目录/styles.css' -Raw
Set-Content '项目目录/styles.css' -Value ($theme + "`n`n/* 原有样式 */`n`n" + $original)
```

### 处理ICP平台数据
```bash
# 1. 清洗数据
cd E:\MulitiWorkFlow\数据处理工具
python clean-data.py raw_data.json cleaned_data.json

# 2. 替换公司信息
python replace-company.py company.json cleaned_data.json final_data.json

# 3. 验证数据
python validate-data.py final_data.json report.json
```

---

## 📝 快速测试

### 测试样式爬取
```bash
cd E:\MulitiWorkFlow\样式爬取工具
python crawl-style.py https://www.sundan.com/ ./test
python generate-variants.py ./test/style_data.json ./test_variants
```

### 测试数据处理
```bash
cd E:\MulitiWorkFlow\数据处理工具
python replace-company.py test_company.json test_data.json test_output.json
python validate-data.py test_output.json test_report.json
```

---

## ⚠️ 注意事项

1. **Git忽略**：测试输出文件已添加到`.gitignore`
2. **备份**：操作前备份原文件（`styles.css.bak`）
3. **编码**：所有文件使用UTF-8编码
4. **Python**：需要Python 3.6+，已安装3.14.1
5. **依赖**：`pip install requests beautifulsoup4`

---

## 🔧 故障排除

### 爬取失败
- 检查网站是否可访问
- 尝试其他网站
- 检查网络连接

### 主题不生效
- 确保CSS文件路径正确
- 检查styles.css是否被正确更新
- 清除浏览器缓存

### 数据替换不完整
- 检查`old_companies`是否包含所有旧公司名称
- 检查公司配置文件格式是否正确

---

## 📞 项目位置

- **南京星颂梦网文项目**：`E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司表演网文ICPEDI\网文\`
- **样式爬取工具**：`E:\MulitiWorkFlow\样式爬取工具\`
- **数据处理工具**：`E:\MulitiWorkFlow\数据处理工具\`

---

**更新时间**：2026-01-31
**版本**：1.0.0