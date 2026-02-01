import re

# 读取SQL文件
with open(r'E:\MulitiWorkFlow\companyProjects\开发中\南京星颂梦网络科技有限公司\xingsongmeng.top\site\data\njssicp.sql', 'r', encoding='utf-8') as f:
    content = f.read()

# 找到my_information表的INSERT语句的起始位置
insert_start = content.find("INSERT INTO `my_information` VALUES")

if insert_start != -1:
    # 从INSERT语句开始，找到第一个分号（SQL语句的结束）
    insert_end = content.find(';', insert_start)
    if insert_end != -1:
        values_part = content[insert_start:insert_end]
        
        # 统计记录数（通过匹配每条记录开始的数字ID）
        records = re.findall(r'\((\d+),', values_part)
        print(f'my_information表有 {len(records)} 条记录')
        
        # 打印前10条记录的ID
        print(f'前10条记录ID: {records[:10]}')
        
        # 统计时间戳
        # my_information表的结构：(id,title,catid,catdir,typename,sort_order,begintime,viewcount,comment_count,description...)
        # begintime是第7个字段（索引6）
        # 提取每条记录的第7个字段
        timestamps = re.findall(r'\(\d+,[^,]+,\d+,\d+,[^,]*,\d+,(\d+)', values_part)
        print(f'找到 {len(timestamps)} 个时间戳')
        
        # 打印前10个时间戳
        for i, ts in enumerate(timestamps[:10]):
            print(f'  记录{i+1} 时间戳: {ts}')
    else:
        print('没有找到INSERT语句的结束分号')
else:
    print('没有找到my_information表的INSERT语句')