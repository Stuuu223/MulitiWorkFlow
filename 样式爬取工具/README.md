# 样式爬取工具使用说明

本工具用于从目标网站爬取CSS样式，提取配色方案，并生成多个主题变体。

---

## 📦 工具清单

| 工具 | 功能 | 状态 |
|------|------|------|
| `crawl-style.py` | 从URL爬取样式 | ✅ 已完成 |
| `generate-variants.py` | 生成主题变体 | ✅ 已完成 |
| `apply-theme.py` | 应用主题到项目 | ⚪ 待开发 |

---

## 🚀 使用方法

### 1. 爬取样式

从目标网站爬取CSS样式和配色方案。

**命令**：
```bash
cd E:\MulitiWorkFlow\样式爬取工具
python crawl-style.py <URL> [output_dir]
```

**示例**：
```bash
# 爬取模板王网站
python crawl-style.py https://www.mobanwang.com/ ./themes/mobanwang

# 爬取素设计网站
python crawl-style.py https://www.sundan.com/ ./themes/sundan
```

**输出文件**：
- `style_data.json` - 提取的样式数据（JSON格式）
- `style_sample.css` - CSS样本文件

**输出数据结构**：
```json
{
  "url": "爬取的URL",
  "colors": ["#ffffff", "#000000", ...],
  "fonts": [
    {"type": "family", "value": "Arial, sans-serif"},
    {"type": "size", "value": "14px"}
  ],
  "layout": {
    "containers": ["div.container", "main.content"],
    "display": ["flex", "grid"],
    "grid-template-columns": ["repeat(3, 1fr)"]
  },
  "palette": {
    "primary": ["#3b82f6", "#2563eb"],
    "secondary": ["#10b981", "#059669"],
    "accent": ["#f59e0b", "#d97706"],
    "neutral": ["#1f2937", "#6b7280"]
  }
}
```

---

### 2. 生成主题变体

基于爬取的配色方案，生成多个主题变体。

**命令**：
```bash
cd E:\MulitiWorkFlow\样式爬取工具
python generate-variants.py <style_data.json> [output_dir]
```

**示例**：
```bash
# 使用爬取的数据生成变体
python generate-variants.py ./themes/mobanwang/style_data.json ./variants/mobanwang
```

**生成的主题**：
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

**输出文件**：
- `variants.json` - 所有主题变体数据
- `theme-*.css` - 各主题的CSS文件
- `README.md` - 主题列表说明

**主题CSS格式**：
```css
/* 蓝紫渐变主题 */
:root {
    --primary-color: #3b82f6;
    --primary-light: #60a5fa;
    --primary-dark: #2563eb;
    --secondary-color: #10b981;
    --secondary-light: #34d399;
    --secondary-dark: #059669;
    --accent-color: #f59e0b;
    --text-primary: #1f2937;
    --text-secondary: #6b7280;
    --bg-primary: #ffffff;
    --bg-secondary: #f8f9fa;
}

.bg-gradient-primary {
    background: linear-gradient(135deg, #3b82f6 0%, #10b981 100%);
}
```

---

## 📂 推荐爬取网站

### 模板网站
- https://www.mobanwang.com/ - 模板王
- http://mymoban.com/ - 我的模板
- https://www.sundan.com/ - 素设计
- https://www.bl.com/ - 站酷网

### 行业网站
根据项目需求选择：
- IT开发：https://www.bootcdn.cn/
- 设计类：https://dribbble.com/
- 商城类：https://www.shopify.com/

---

## 🎯 使用流程

### 完整流程

```
1. 爬取样式
   ↓
2. 生成主题变体
   ↓
3. 选择合适的主题
   ↓
4. 应用到项目（手动或自动）
```

### 示例：为网文平台创建主题

```bash
# 1. 爬取模板王网站
cd E:\MulitiWorkFlow\样式爬取工具
python crawl-style.py https://www.mobanwang.com/ ./themes/mobanwang

# 2. 生成主题变体
python generate-variants.py ./themes/mobanwang/style_data.json ./variants/mobanwang

# 3. 查看生成的主题
ls ./variants/mobanwang/

# 4. 选择主题（如：蓝紫渐变）
# 复制 theme-蓝紫渐变.css 到项目目录

# 5. 在项目中引入主题CSS
# <link rel="stylesheet" href="theme-蓝紫渐变.css">
```

---

## 🎨 主题说明

### 主题配色方案

| 主题 | 主色 | 辅色 | 适用场景 |
|------|------|------|----------|
| 原始配色 | 爬取网站的原色 | 爬取网站的辅色 | 保留原网站风格 |
| 暖色调 | 橙色/红色系 | 黄色系 | 活力、温暖 |
| 冷色调 | 蓝色/青色系 | 绿色系 | 专业、冷静 |
| 明亮配色 | 浅色系 | 亮色系 | 清新、明亮 |
| 暗色配色 | 深色系 | 黑色系 | 现代、高端 |
| 蓝紫渐变 | 蓝色 | 紫色 | 科技、创新 |
| 青绿清新 | 青色 | 绿色 | 自然、健康 |
| 粉橙温暖 | 粉色 | 橙色 | 温馨、友好 |
| 蓝绿科技 | 蓝色 | 绿色 | 科技、环保 |
| 紫红浪漫 | 紫色 | 红色 | 浪漫、时尚 |

---

## ⚠️ 注意事项

1. **反爬机制**
   - 部分网站可能有反爬机制
   - 遇到403/429错误时，可以更换User-Agent或添加延迟

2. **CSS复杂性**
   - 复杂的CSS可能无法完全提取
   - 建议选择结构清晰的网站

3. **配色准确性**
   - 自动提取的配色可能不完美
   - 可以手动微调生成的CSS变量

4. **浏览器兼容性**
   - 生成的CSS使用现代CSS变量
   - 需要现代浏览器支持

---

## 🔧 高级用法

### 自定义主题变体

修改 `generate-variants.py` 中的 `generate_all_variants()` 方法，添加自定义变体：

```python
# 添加自定义变体
variants.append(self.generate_variant('自定义主题', hue_shift=0.2, brightness_shift=0.1))
```

### 手动调整配色

编辑生成的 `theme-*.css` 文件，修改CSS变量：

```css
:root {
    --primary-color: #your-color;  /* 修改主色 */
    --secondary-color: #your-color;  /* 修改辅色 */
}
```

---

## 📊 输出示例

### 爬取输出
```
🚀 开始爬取: https://www.mobanwang.com/
📄 发现 5 个CSS文件
✅ 获取CSS: https://www.mobanwang.com/css/style.css
✅ 获取CSS: https://www.mobanwang.com/css/theme.css
...
✅ 爬取完成！
   - 提取颜色: 156 个
   - 提取字体: 23 个
   - 输出目录: E:\MulitiWorkFlow\样式爬取工具\themes\mobanwang
```

### 主题生成输出
```
✅ 已生成 10 个主题变体
   - 输出目录: E:\MulitiWorkFlow\样式爬取工具\variants\mobanwang
   - 使用方法: 复制对应的theme-*.css文件到项目目录
```

---

## 🐛 常见问题

### Q1: 爬取失败，提示403错误
A: 网站有反爬机制，可以尝试：
- 更换User-Agent
- 添加延迟（sleep）
- 使用代理IP

### Q2: 提取的颜色不准确
A: 可能原因：
- 网站使用动态CSS
- 颜色在JavaScript中定义
- 解决方法：手动检查网页，提取关键颜色

### Q3: 生成的主题CSS不生效
A: 检查：
- CSS文件路径是否正确
- 是否在其他样式之后引入
- 浏览器是否支持CSS变量

---

## 📝 更新日志

### 2026-01-31
- ✅ 创建crawl-style.py
- ✅ 创建generate-variants.py
- ✅ 支持从URL爬取样式
- ✅ 支持生成10种主题变体
- ✅ 自动提取配色方案

---

## 📞 联系方式

如有问题，请查看开发进度文档或联系开发人员。