sql = "INSERT INTO `dsc_goods` VALUES (54,123,0,205,'ECS000054','96','三协伺服电机MY500N2LN07 50W （50W不带刹车','+',83,0,'',1000,0.000,0,701.80,0.00,638.00,0.00,0,0,1,'','','<!-- web详情 --></div>','','http://www.srdgc.com/static/upload/images/goods/2021/12/20/1639988339122741.png','http://www.srdgc.com/static/upload/images/goods/2021/12/20/1639988197860103.jpg','http://www.srdgc.com/static/upload/images/goods/2021/12/20/1639988197860103.jpg',1,'',1,1,0,0,1759787236,100,0,1,1,1,0,0,0,0,1629778324,0,'',0,0,0,NULL,0,0,0,0,0,0,0,0,5,'','',0,0,0,0,0,0,0.00,'xiaohaomaorongwanju',NULL,NULL,'',0.00,2,0.00,0,'个','',0.00,0,'0',0,0,0,'products',0,0.00,0.00)"
fields = sql.split(',')
print(f'Total fields: {len(fields)}')
for i in range(len(fields)):
    print(f'Field {i}: {fields[i][:50]}')