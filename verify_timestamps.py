import re
from datetime import datetime

# 验证ICP数据库
print("=== ICP数据库 (njssicp.sql) ===")
with open(r'E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司\xingsongmeng.top\site\data\njssicp.sql', 'r', encoding='utf-8') as f:
    content = f.read()

# 查找my_information的INSERT语句，看看有多少个VALUES
pattern = r"INSERT INTO `my_information` VALUES"
matches = list(re.finditer(pattern, content))
print(f'找到 {len(matches)} 个INSERT INTO `my_information`语句')

# 提取第一个INSERT语句后的内容，用逗号分割VALUES
for match in matches:
    start = match.end()
    # 找到这一行结束的位置
    end = content.find('\n', start)
    if end == -1:
        end = len(content)
    line_content = content[start:end]
    print(f'  第一个INSERT语句包含的内容长度: {len(line_content)} 字符')
    # 计算有多少个VALUES
    values_count = line_content.count('),(')
    print(f'  估计有 {values_count} 条记录')
    break

# 提取所有begintime值
pattern = r"INSERT INTO `my_information` VALUES \((?:[^,]+,){6}(\d+)"
all_timestamps = []
for match in re.finditer(pattern, content):
    ts = match.group(1)
    all_timestamps.append(int(ts))
    dt = datetime.fromtimestamp(int(ts))
    weekday = "一二三四五六日"[dt.weekday()]
    print(f'  记录{len(all_timestamps)}: {ts} -> {dt.strftime("%Y-%m-%d %H:%M")} (周{weekday})')
    if len(all_timestamps) >= 10:
        print(f'  ... (共{len(all_timestamps)}条记录)')
        break

# 验证EDI数据库
print("\n=== EDI数据库 (njssedi.sql) ===")
with open(r'E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司\xingsongmeng.top\site\data\njssedi.sql', 'r', encoding='utf-8') as f:
    content = f.read()

# 提取所有add_time值
pattern = r"INSERT INTO `dsc_goods` VALUES \((?:[^,]+,){34}(\d+)"
all_timestamps = []
for match in re.finditer(pattern, content):
    ts = match.group(1)
    all_timestamps.append(int(ts))
    dt = datetime.fromtimestamp(int(ts))
    weekday = "一二三四五六日"[dt.weekday()]
    print(f'  商品{len(all_timestamps)}: {ts} -> {dt.strftime("%Y-%m-%d %H:%M")} (周{weekday})')
    if len(all_timestamps) >= 10:
        print(f'  ... (共{len(all_timestamps)}条商品)')
        break

print(f"\n总统计: ICP {len(all_timestamps)} 条记录, EDI {len(all_timestamps)} 条商品")