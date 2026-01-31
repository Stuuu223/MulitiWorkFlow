# 信息发布平台开发任务说明
========================================
网站基本信息
========================================
logo: 主目录下logo.png
favicon: 主目录下favicon.ico
公司名称: 海南资享荟文化传媒有限公司
备案号: 琼ICP备2026001604号-1
公司地址: 海南省陵水黎族自治县英州镇乐活大道1号清水湾国际信息产业园2-A幢2A-1-217号
联系电话: 18927551854
电子邮箱: 18927551854@163.com
========================================
项目概述
========================================
基于提供的MySQL数据库结构(scticp.sql)，开发一个功能完整的信息发布平台。该平台参考 http://xzxingluo.cn/ 的设计风格和功能特点，是一个类似58同城、赶集网的生活信息分类发布平台。

**核心原则：所有功能必须围绕给定的数据库表结构进行开发，不得随意修改数据库结构，必须充分利用已有字段和表关系。**

========================================
网站基本信息
========================================
网站名称: 信息发布平台（可自定义）
技术栈: PHP + MySQL + HTML5 + CSS3 + JavaScript
框架建议: Laravel 10.x 或 ThinkPHP 8.x（根据开发便利性选择）
数据库: MySQL 5.7+（已提供scticp.sql数据结构）

========================================
参考网站特点分析
========================================
页面样式参考 http://xzxingluo.cn/ https://www.68design.net/do/  https://ainote.ahjxabk.com/#/login https://www.xiaoyuer.com/ ：

1. 页面样式 布局 颜色 要多样化 参考多个网站适当符合 要有美感设计感
2. 首页展示最新发布的信息列表
3. 信息卡片展示：图片、标题、分类、发布方、发布时间、热度
4. 分类清晰：图标设计、平面设计、景观设计、动漫设计、服装设计等
5. 简洁的卡片式布局，信息密度适中
6. 图片预览功能
7. 用户可以发布、浏览信息

========================================
数据库表结构详细说明（必须严格遵循）
========================================

【核心表 - 必须使用】

1. my_information - 信息主表（核心中的核心）
   - 字段说明：
     * id: 信息ID（主键，自增）
     * title: 信息标题
     * gid: 组ID（关联my_category.gid）
     * catid: 分类ID（关联my_category.catid）
     * catname: 分类名称
     * areaid: 地区ID（关联my_area.areaid）
     * begintime: 开始时间
     * activetime: 激活时间
     * endtime: 结束时间
     * content: 信息内容（HTML格式）
     * userid: 用户ID（关联my_member.id）
     * contact_who: 联系人
     * tel: 联系电话
     * attr: 属性（JSON格式，存储自定义字段）
     * parent_cate_name: 父分类名称
     * hit: 浏览量
     * ismember: 是否会员发布
     * ip: 发布IP
     * ip2area: IP归属地
     * info_level: 信息等级（置顶等级）
     * img_path: 图片路径
     * img_count: 图片数量
     * price: 价格
     * ifred: 是否红色
     * ifbold: 是否加粗
     * certify: 认证标识
     * dir_typename: 目录类型名称
     * upgrade_type: 升级类型
     * upgrade_time: 升级时间
     * upgrade_time_list: 列表页升级时间
     * upgrade_type_list: 列表页升级类型
     * upgrade_type_index: 首页升级类型
     * upgrade_time_index: 首页升级时间
     * qq: QQ号
     * email: 邮箱
     * mappoint: 地图坐标
     * latitude: 纬度
     * longitude: 经度

   - 使用场景：
     * 发布信息时插入记录
     * 首页/列表页查询展示
     * 详情页查询详情
     * 后台管理查询和操作
     * 必须使用所有关键字段：title, catid, catname, areaid, content, userid, contact_who, tel, price, img_path, hit

2. my_category - 信息分类表
   - 字段说明：
     * catid: 分类ID（主键，自增）
     * if_view: 是否可见
     * color: 分类颜色
     * catname: 分类名称
     * icon: 分类图标
     * usecoin: 使用金币
     * title: SEO标题
     * keywords: SEO关键词
     * description: SEO描述
     * parentid: 父分类ID
     * gid: 组ID
     * modid: 模型ID（关联my_info_typemodels.id）
     * catorder: 分类排序
     * if_upimg: 是否上传图片
     * if_mappoint: 是否地图标注
     * dir_type: 目录类型
     * dir_typename: 目录类型名称
     * template: 模板名称
     * template_info: 详情页模板
     * html_dir: HTML目录
     * htmlpath: HTML路径

   - 使用场景：
     * 首页分类导航展示
     * 发布信息时选择分类
     * 列表页分类筛选
     * 必须使用：catid, catname, parentid, catorder, icon

3. my_member - 会员表
   - 字段说明：
     * id: 用户ID（主键，自增）
     * userid: 用户名
     * openid: 微信OpenID
     * openid_wx: 企业微信OpenID
     * userpwd: 密码（MD5加密）
     * catid: 关注的分类
     * areaid: 关注的地区
     * cname: 公司名称
     * tname: 真实姓名
     * introduce: 个人简介
     * sex: 性别（男/女）
     * tel: 电话
     * address: 地址
     * busway: 公交路线
     * mappoint: 地图坐标
     * qq: QQ
     * msn: MSN
     * email: 邮箱
     * template: 模板
     * keywords: 关键词
     * logo: Logo图片
     * prelogo: Logo缩略图
     * banner: Banner图片
     * safequestion: 安全问题
     * safeanswer: 安全答案
     * levelid: 会员等级ID
     * money_own: 余额
     * credit: 积分
     * credits: 信用等级
     * score: 分数
     * joinip: 注册IP
     * loginip: 登录IP
     * jointime: 注册时间
     * logintime: 登录时间
     * web: 网站
     * per_certify: 个人认证（0=未认证，1=已认证）
     * com_certify: 企业认证（0=未认证，1=已认证）
     * if_corp: 是否企业用户
     * ifindex: 是否首页展示
     * iflist: 是否列表展示
     * mobile: 手机号
     * levelup_time: 升级时间
     * hit: 浏览量
     * status: 状态（0=禁用，1=正常）
     * qdtime: 签到时间

   - 使用场景：
     * 用户注册时插入记录
     * 用户登录验证
     * 个人中心信息展示和编辑
     * 发布信息时关联用户
     * 必须使用：id, userid, userpwd, email, tel, levelid, money_own, credit, per_certify, com_certify, status

4. my_admin - 管理员表
   - 字段说明：
     * id: 管理员ID（主键，自增）
     * userid: 管理员用户名
     * pwd: 密码（MD5加密）
     * uname: 用户昵称
     * tname: 真实姓名
     * email: 邮箱
     * typeid: 类型ID（关联my_admin_type.id）
     * logintime: 登录时间
     * loginip: 登录IP

   - 使用场景：
     * 后台管理员登录
     * 权限验证
     * 操作日志记录

5. my_comment - 评论表
   - 字段说明：
     * id: 评论ID（主键，自增）
     * userid: 用户ID（关联my_member.id）
     * content: 评论内容
     * pubtime: 发布时间
     * ip: IP地址
     * comment_level: 评论等级
     * typeid: 类型ID（信息ID）
     * type: 类型（information/news/goods等）

   - 使用场景：
     * 信息详情页评论功能
     * 评论列表展示
     * 评论删除

6. my_info_img - 信息图片表
   - 字段说明：
     * id: 图片ID（主键，自增）
     * image_id: 图片ID
     * path: 图片路径
     * prepath: 缩略图路径
     * infoid: 信息ID（关联my_information.id）
     * uptime: 上传时间

   - 使用场景：
     * 发布信息时上传多图
     * 信息详情页展示图片
     * 首页/列表页展示缩略图
     * 必须使用：path, prepath, infoid

7. my_area - 地区分类表
   - 字段说明：
     * areaid: 地区ID（主键，自增）
     * areaname: 地区名称
     * parentid: 父地区ID
     * areaorder: 地区排序

   - 使用场景：
     * 发布信息时选择地区
     * 列表页地区筛选
     * 必须使用：areaid, areaname, parentid

8. my_corp - 行业分类表
   - 字段说明：
     * corpid: 行业ID（主键，自增）
     * corpname: 行业名称
     * parentid: 父行业ID
     * corporder: 行业排序

   - 使用场景：
     * 企业用户选择行业
     * 行业筛选

9. my_announce - 公告表
   - 字段说明：
     * id: 公告ID（主键，自增）
     * title: 公告标题
     * redirecturl: 跳转URL
     * titlecolor: 标题颜色
     * content: 公告内容
     * author: 作者
     * pubdate: 发布时间
     * begintime: 开始时间
     * endtime: 结束时间
     * hits: 浏览量

   - 使用场景：
     * 首页公告展示
     * 后台发布公告

10. my_faq - 帮助文档表
    - 字段说明：
      * id: 文档ID（主键，自增）
      * typeid: 类型ID（关联my_faq_type.id）
      * title: 标题
      * content: 内容

    - 使用场景：
      * 帮助中心展示
      * 常见问题解答

11. my_about - 关于我们表
    - 字段说明：
      * id: ID（主键，自增）
      * typename: 类型名称
      * content: 内容
      * displayorder: 显示顺序
      * pubdate: 发布时间
      * dir_type: 目录类型
      * dir_typename: 目录类型名称

    - 使用场景：
      * 关于我们页面
      * 联系我们
      * 隐私政策
      * 服务协议

【辅助表 - 根据需要使用】

12. my_info_typemodels - 信息模型表
    - 字段：id, name, displayorder, type, options
    - 使用场景：不同分类使用不同的信息模型

13. my_info_typeoptions - 信息字段选项表
    - 字段：optionid, classid, displayorder, title, description, identifier, type, rules, available, required, search
    - 使用场景：自定义字段选项

14. my_admin_type - 管理员类型表
    - 字段：id, typename, ifsystem, purviews
    - 使用场景：管理员权限管理

15. my_admin_record_action - 管理员操作记录表
    - 字段：id, adminid, pubdate, ip, action
    - 使用场景：记录管理员操作日志

16. my_admin_record_login - 管理员登录记录表
    - 字段：id, adminid, adminpwd, pubdate, ip, result
    - 使用场景：记录管理员登录日志

17. my_certification - 认证表
    - 字段：id, typeid, userid, img_path, pubtime
    - 使用场景：个人/企业认证图片存储

18. my_faq_type - 帮助文档类型表
    - 字段：id, typename
    - 使用场景：帮助文档分类

19. my_flink - 友情链接表
    - 字段：id, ifindex, catid, url, webname, weblogo, dayip, pr, msg, name, qq, email, typeid, ischeck, ordernumber, createtime
    - 使用场景：友情链接管理

20. my_badwords - 敏感词表
    - 字段：words, view, ifcheck
    - 使用场景：内容过滤

21. my_config - 配置表  ⚠️ 必须把MD文件中的站点信息更新到my_config表

    - 字段：description, value, type

    - 使用场景：系统配置存储

    - ⚠️ 必须配置的字段：

      * site_name: 网站名称

      * site_url: 网站URL

      * site_title: 网站标题

      * site_keywords: SEO关键词

      * site_description: SEO描述

      * company_name: 公司名称（海南资享荟文化传媒有限公司）

      * icp_number: 备案号（琼ICP备2026001604号-1）

      * icp_url: 备案查询URL（https://beian.miit.gov.cn）

      * company_address: 公司地址

      * company_phone: 联系电话（18927551854）

      * company_email: 电子邮箱（18927551854@163.com）

      * info_publish_price: 信息发布价格（4.98）

      * info_upgrade_list_price: 列表置顶价格（30）

      * info_upgrade_index_price: 首页置顶价格（30）

      * member_discount_rate: 会员折扣率（0.8）

    - ⚠️ 初始化方法：执行 fix_db.php 或 update_complete.sql



========================================

数据库初始化要求（必须执行）========================================



⚠️ 项目启动前必须执行以下操作：



1. 导入初始数据库结构

   ```bash

   mysql -u root -p bwicp < bwicp.sql

   ```



2. 执行数据修复脚本（包含所有必需内容）

   ```bash

   php fix_db.php

   ```

   或使用SQL脚本：

   ```bash

   mysql -u root -p bwicp < update_complete.sql

   ```



3. 验证数据完整性

   - 检查 my_about 表是否包含以下内容（没有则杜撰）：

     ✅ 平台简介（dir_typename: pingtaijianjie）

     ✅ 联系方式（dir_typename: contactus）- 必须包含海南资享荟文化传媒有限公司信息

     ✅ 隐私政策（dir_typename: privacy）

     ✅ 服务协议（dir_typename: agreement）

     ✅ 收费标准（dir_typename: price）- 默认4.98元/条，推广30元/天

   

   - 检查 my_config 表是否包含站点配置：

     ✅ site_name, company_name, icp_number, company_phone等所有字段



4. 创建sessions目录

   ```bash

   mkdir sessions

   ```



========================================

数据库操作规范（必须遵循）========================================

1. my_information表操作
   ```php
   // 查询最新信息（首页）
   SELECT * FROM my_information 
   WHERE status = 1 
   ORDER BY begintime DESC 
   LIMIT 20

   // 查询分类信息（列表页）
   SELECT * FROM my_information 
   WHERE catid = ? AND status = 1 
   ORDER BY begintime DESC 
   LIMIT 20 OFFSET ?

   // 查询信息详情（详情页）
   SELECT * FROM my_information 
   WHERE id = ?

   // 发布信息
   INSERT INTO my_information (title, catid, catname, areaid, content, userid, contact_who, tel, price, begintime, ip, ip2area) 
   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

   // 更新浏览量
   UPDATE my_information SET hit = hit + 1 WHERE id = ?

   // 删除信息
   DELETE FROM my_information WHERE id = ?
   ```

2. my_member表操作
   ```php
   // 用户注册
   INSERT INTO my_member (userid, userpwd, email, tel, jointime, joinip, status) 
   VALUES (?, ?, ?, ?, ?, ?, 1)

   // 用户登录验证
   SELECT * FROM my_member 
   WHERE userid = ? AND userpwd = ? AND status = 1

   // 更新登录时间
   UPDATE my_member SET logintime = ?, loginip = ? WHERE id = ?

   // 查询用户信息
   SELECT * FROM my_member WHERE id = ?
   ```

3. my_category表操作
   ```php
   // 查询所有分类（导航）
   SELECT * FROM my_category 
   WHERE if_view = 1 
   ORDER BY catorder ASC

   // 查询子分类
   SELECT * FROM my_category 
   WHERE parentid = ? AND if_view = 1 
   ORDER BY catorder ASC

   // 查询分类详情
   SELECT * FROM my_category WHERE catid = ?
   ```

4. my_info_img表操作
   ```php
   // 查询信息图片
   SELECT * FROM my_info_img WHERE infoid = ? ORDER BY id ASC

   // 上传图片
   INSERT INTO my_info_img (path, prepath, infoid, uptime) 
   VALUES (?, ?, ?, ?)

   // 删除信息图片
   DELETE FROM my_info_img WHERE infoid = ?
   ```

5. my_comment表操作
   ```php
   // 查询信息评论
   SELECT * FROM my_comment 
   WHERE typeid = ? AND type = 'information' 
   ORDER BY pubtime DESC

   // 发表评论
   INSERT INTO my_comment (userid, content, pubtime, ip, typeid, type) 
   VALUES (?, ?, ?, ?, ?, 'information')

   // 删除评论
   DELETE FROM my_comment WHERE id = ?
   ```

6. my_area表操作
   ```php
   // 查询所有地区
   SELECT * FROM my_area ORDER BY areaorder ASC

   // 查询子地区
   SELECT * FROM my_area WHERE parentid = ? ORDER BY areaorder ASC
   ```

========================================
常见问题与解决方案（重要！）
========================================

1. CSS样式冲突和覆盖问题
   - 问题：多个CSS样式定义同一元素，导致样式不生效
   - 解决：
     * 使用更具体的选择器（如 .container .article-item）
     * 使用 !important 标记重要样式
     * 避免使用内联样式，优先使用外部CSS文件
     * 检查样式加载顺序，后加载的会覆盖前面的

2. 内联样式无法被CSS覆盖
   - 问题：HTML元素的style属性定义的内联样式优先级最高，CSS无法覆盖
   - 解决：
     * 必须使用 !important 标记（如 height: auto !important;）
     * 优先修改模板文件，移除内联样式
     * 示例：.detail-desc__imgPlayer__newpost { height: auto !important; }

3. 图片显示不全问题
   - 问题：图片列表只显示部分图片，被容器裁剪
   - 解决：
     * 检查父容器的 overflow 属性，设置为 visible
     * 检查 height 属性，设置为 auto
     * 检查 max-width 限制，合理设置或移除
     * 使用 flexbox 布局的 flex-wrap: wrap 允许换行
     * 示例：
       ```css
       .imgplayerlist {
           overflow: visible !important;
           flex-wrap: wrap !important;
       }
       .imgplayerlist li {
           max-width: none;
           flex: 0 0 auto;
       }
       ```

4. 链接点击无反应
   - 问题：整个卡片设置了 cursor: pointer 但不是链接，点击不跳转
   - 解决：
     * 将整个卡片容器改为 <a> 标签
     * 或使用 JavaScript 处理点击事件
     * 示例：
       ```html
       <!-- 错误 -->
       <div class="article-item">
           <h3><a href="/detail.php">标题</a></h3>
       </div>
       
       <!-- 正确 -->
       <a href="/detail.php" class="article-item">
           <h3>标题</h3>
       </a>
       ```

5. PHP数组键不存在警告
   - 问题：访问不存在的数组键导致 Undefined array key 警告
   - 解决：
     * 使用 isset() 检查键是否存在
     * 使用 null 合并运算符 ?? 提供默认值
     * 示例：
       ```php
       // 错误
       echo $info['address'];
       
       // 正确
       echo isset($info['address']) ? $info['address'] : '';
       // 或
       echo $info['address'] ?? '';
       ```

6. PHP语法错误：缺少endif
   - 问题：删除代码时破坏了 if/endif 配对
   - 解决：
     * 删除代码时必须同时删除 if/endif 或使用大括号语法
     * 使用 php -l 检查语法
     * 示例：
       ```php
       // 删除时必须保持配对
       <?php if ($condition): ?>
           内容
       <?php endif; ?>
       ```

7. 正则表达式转义问题
   - 问题：sed 命令中的正则表达式特殊字符未转义
   - 解决：
     * 使用单引号包裹正则表达式
     * 使用 PHP 脚本处理复杂的字符串替换
     * 示例：
       ```php
       $content = preg_replace('/src="\\//', 'src="https://', $content);
       ```

8. 数据库查询条件错误
   - 问题：WHERE dir_type = ? 查询不到数据
   - 解决：
     * 检查数据库中实际的 dir_type 值
     * 使用正确的数据类型（字符串 vs 整数）
     * 添加调试输出查看实际查询结果
     * 示例：
       ```php
       // 先查询所有数据看看
       $stmt = $db->query("SELECT * FROM my_about");
       print_r($stmt->fetchAll(PDO::FETCH_ASSOC));
       ```

9. CSS选择器优先级问题
   - 问题：样式定义了但不生效
   - 解决：
     * 使用浏览器开发者工具查看实际应用的样式
     * 增加选择器 specificity（如 .parent .child）
     * 使用 !important（谨慎使用）
     * 检查样式文件是否正确加载

10. 响应式布局问题
    - 问题：移动端显示错乱
    - 解决：
      * 使用 @media 查询定义不同屏幕尺寸的样式
      * 使用 flexbox 布局自动适应
      * 使用百分比宽度代替固定像素
      * 示例：
        ```css
        @media (max-width: 768px) {
            .article-item {
                padding: 20px;
                flex-direction: column;
            }
        }
        ```

========================================
开发规范与最佳实践
========================================

1. 文件修改前备份
   ```bash
   cp file.php file.php.bak
   ```

2. 检查PHP语法
   ```bash
   php -l file.php
   ```

3. 使用预处理语句防止SQL注入
   ```php
   $stmt = $db->prepare("SELECT * FROM table WHERE id = ?");
   $stmt->execute([$id]);
   ```

4. 转义输出防止XSS
   ```php
   echo e($data); // 或 htmlspecialchars($data)
   ```

5. 检查数组键是否存在
   ```php
   $value = $array['key'] ?? '';
   ```

6. CSS优先级原则
   - 内联样式 > ID选择器 > 类选择器 > 标签选择器
   - !important 优先级最高
   - 更具体的选择器优先级更高

7. 调试技巧
   - 使用 var_dump() 或 print_r() 输出变量
   - 使用 error_log() 记录日志
   - 使用浏览器开发者工具检查元素和样式
   - 使用 Network 标签检查请求和响应

========================================
页面与数据库映射关系（必须严格遵循）
========================================

1. index.php - 主页
   - 查询my_information: 获取最新信息列表
   - 查询my_category: 获取分类导航
   - 查询my_area: 获取地区列表
   - 查询my_announce: 获取公告
   - 统计my_information: 信息总数
   - 统计my_member: 用户总数

2. list.php - 分类列表页
   - 查询my_category: 获取当前分类信息
   - 查询my_information: 获取该分类下的信息列表（WHERE catid = ?）
   - 查询my_area: 地区筛选
   - 查询my_info_img: 获取信息图片

3. info.php - 信息详情页
   - 查询my_information: 获取信息详情（WHERE id = ?）
   - 查询my_member: 获取发布者信息（WHERE id = ?）
   - 查询my_info_img: 获取信息图片（WHERE infoid = ?）
   - 查询my_comment: 获取评论列表（WHERE typeid = ?）
   - 更新my_information: 增加浏览量（UPDATE hit = hit + 1）

4. publish.php - 发布信息页
   - 查询my_category: 获取分类列表（发布时选择）
   - 查询my_area: 获取地区列表（发布时选择）
   - 插入my_information: 保存发布的信息
   - 插入my_info_img: 保存上传的图片

5. login.php - 登录页面
   - 查询my_member: 验证用户名和密码
   - 更新my_member: 更新登录时间和IP

6. register.php - 注册页面
   - 插入my_member: 保存新用户信息

7. user.php - 个人中心
   - 查询my_member: 获取用户信息
   - 查询my_information: 获取用户发布的信息（WHERE userid = ?）
   - 查询my_certification: 获取认证信息
   - 更新my_member: 修改用户信息

8. admin/index.php - 后台管理
   - 查询my_admin: 验证管理员登录
   - 查询my_information: 信息管理
   - 查询my_member: 用户管理
   - 查询my_category: 分类管理
   - 查询my_comment: 评论管理
   - 插入my_admin_record_action: 记录操作日志

9. about.php - 关于我们/文章系统
   - 查询my_about: 获取文章列表
   - 根据type参数获取具体文章内容
   - 无type参数时显示文章列表
   - 必须要有 平台简介 联系方式 隐私政策 服务协议 收费标准 没有则杜撰 收费标准默认为发布信息收费 逻辑要同步实现


10. help.php - 帮助中心
    - 查询my_about: 获取帮助文档列表
    - 根据type参数获取具体文档内容
    - 无type参数时显示文档列表

========================================
技术要求
========================================
- 后端语言: PHP 8.0+
- 框架选择: Laravel 10.x（推荐）或 ThinkPHP 8.x
- 数据库: MySQL 5.7+（必须使用scticp.sql）
- 前端技术: HTML5 + CSS3 + JavaScript (ES6+)
- 模板引擎: Blade (Laravel) 或 ThinkPHP模板引擎
- 响应式设计: 支持PC端和移动端
- 兼容性: Chrome、Firefox、Safari、Edge主流浏览器
- 安全性: 防SQL注入、XSS攻击、CSRF防护

========================================
页面清单（按优先级）
========================================

【必须完成】
1. index.php - 主页
   - 查询my_information获取最新信息列表（使用title, catname, img_path, begintime, hit字段）
   - 查询my_category获取分类导航（使用catid, catname, icon字段）
   - 查询my_area获取地区列表
   - 查询my_announce获取公告
   - 统计数据展示（统计my_information和my_member表）
   - 搜索框（搜索my_information表）

2. list.php - 分类列表页
   - 查询my_category获取当前分类信息
   - 查询my_information获取该分类信息列表（WHERE catid = ?）
   - 查询my_area地区筛选
   - 查询my_info_img获取图片
   - 分页功能

3. info.php - 信息详情页
   - 查询my_information获取信息详情（WHERE id = ?）
   - 查询my_member获取发布者信息（WHERE id = my_information.userid）
   - 查询my_info_img获取图片（WHERE infoid = ?）
   - 查询my_comment获取评论（WHERE typeid = ?）
   - 更新my_information浏览量

4. publish.php - 发布信息页
   - 查询my_category获取分类列表
   - 查询my_area获取地区列表
   - 插入my_information保存信息
   - 插入my_info_img保存图片

5. login.php - 登录页面
   - 查询my_member验证登录
   - 更新my_member登录信息

6. register.php - 注册页面
   - 插入my_member保存用户

7. user.php - 个人中心
   - 查询my_member获取用户信息
   - 查询my_information获取用户发布信息
   - 更新my_member修改信息

8. admin/index.php - 后台管理
   - 查询my_admin验证登录
   - 查询my_information信息管理
   - 查询my_member用户管理
   - 查询my_category分类管理
   - 查询my_comment评论管理

【建议完成】
9. search.php - 搜索结果页
   - 搜索my_information表

10. about.php - 关于我们
    - 查询my_about表
    - 实现文章列表和详情页面

11. help.php - 帮助中心
    - 查询my_about表
    - 实现帮助文档列表和详情页面

========================================
功能模块与数据库映射（必须严格遵循）
========================================

1. 用户系统
   - 注册: INSERT INTO my_member
   - 登录: SELECT FROM my_member WHERE userid = ? AND userpwd = ?
   - 个人信息: SELECT/UPDATE my_member
   - 认证: UPDATE my_member (per_certify/com_certify) + INSERT INTO my_certification

2. 信息发布
   - 发布: INSERT INTO my_information + INSERT INTO my_info_img
   - 编辑: UPDATE my_information
   - 删除: DELETE FROM my_information + DELETE FROM my_info_img
   - 置顶: UPDATE my_information (info_level字段)
   - 加粗: UPDATE my_information (ifbold字段)

3. 信息浏览
   - 列表: SELECT FROM my_information WHERE catid = ?
   - 详情: SELECT FROM my_information WHERE id = ?
   - 搜索: SELECT FROM my_information WHERE title LIKE ?
   - 筛选: SELECT FROM my_information WHERE catid = ? AND areaid = ?
   - 排序: ORDER BY begintime DESC / hit DESC

4. 互动功能
   - 评论: INSERT INTO my_comment
   - 收藏: 需要创建新表（数据库中无此表，可跳过或自行创建）
   - 举报: INSERT INTO my_info_report（数据库中有此表）

5. 后台管理
   - 信息审核: UPDATE my_information
   - 用户管理: SELECT/UPDATE/DELETE my_member
   - 分类管理: SELECT/UPDATE/DELETE my_category
   - 评论管理: SELECT/DELETE my_comment
   - 操作日志: INSERT INTO my_admin_record_action

========================================
设计要求
========================================

1. 导航栏（所有页面统一）
   - ✅ Logo显示：仅显示logo.png图片，不显示公司名称
   - 主导航：首页、分类信息、发布信息、个人中心、帮助中心
   - 分类导航（查询my_category表，使用catid, catname, icon字段）- 横向滚动
   - 搜索框
   - 登录/注册或用户信息（查询my_member表）

2. 首页布局（现代化双栏设计，参考68design.net）
   - ✅ Hero Banner主视觉区域：
     * 大标题："发现优质信息 连接美好生活"
     * 副标题："一站式信息发布平台，海量分类信息等你探索"
     * 两个CTA按钮："发布信息"（主按钮，白色）和"浏览信息"（次要按钮，半透明）
     * 右侧统计卡片：信息总数、用户数量、分类数量
   - ✅ 公告栏：查询my_announce表，黄色渐变背景
   - ✅ 推荐信息区：横向滚动卡片布局，显示8条推荐信息（iftop=1）
   - ✅ 分类快捷导航：8个分类的快速入口，4列网格布局
   - ✅ 最新信息列表：双栏网格布局（grid-template-columns: repeat(2, 1fr)）
     * 左侧主内容区域（flex: 1）
     * 右侧边栏（320px固定宽度）
   - ✅ 侧边栏内容：
     * 热门排行（前6条，按hit降序）
     * 全部分类列表
     * 快速发布CTA卡片
   - ✅ 平台优势：4个卡片展示（快速发布、海量用户、智能推荐、安全可靠）

3. 配色方案（多样化设计，不再单一）
   - ✅ 主色调：青绿色渐变 #00d2d3 → #00b894（清新感）
   - ✅ 辅助色：橙粉色渐变 #ff9f43 → #fd79a8（温暖感）
   - ✅ 第三色调：深蓝色渐变 #0984e3 → #6c5ce7（专业感）
   - ✅ 功能色：
     * 成功色：#00b894（绿色渐变）
     * 警告色：#fdcb6e（橙色渐变）
     * 危险色：#ee5253（红色渐变）
     * 信息色：#0984e3（蓝色渐变）
   - ✅ 背景色：
     * 主背景：#f8f9fa（浅灰）
     * 卡片背景：#ffffff（白色）
     * 渐变背景：#f8f9fa → #e9ecef
   - ✅ 阴影系统：5级阴影（xs/sm/md/lg/xl）

4. 信息卡片设计（现代化卡片）
   - ✅ 双栏网格布局
   - ✅ 图片区：200px高度，悬停放大效果
   - ✅ 叠加层：显示浏览量
   - ✅ 徽章：置顶/推荐标签
   - ✅ 内容区：
     * 标题（最多2行，超出省略）
     * 元信息：分类、相对时间
     * 价格（橙粉色渐变文字）
     * 摘要（最多2行）
   - ✅ 悬停效果：上浮4px + 阴影加深

5. 信息详情页
   - ✅ 大图展示（查询my_info_img）
   - ✅ 信息标题（my_information.title）
   - ✅ 发布时间、浏览量（my_information.begintime, hit）
   - ✅ 发布者信息（查询my_member，使用tname, per_certify, com_certify字段）
   - ✅ 联系方式（my_information.contact_who, tel）
   - ✅ 信息内容（my_information.content）
   - ✅ 图片轮播（查询my_info_img）
   - ✅ 相关推荐（查询my_information同分类信息）
   - ✅ 评论区（查询my_comment）

6. 交互设计
   - ✅ 悬停动画：卡片上浮、图片放大、按钮阴影
   - ✅ 滚动效果：横向滚动区域美化滚动条
   - ✅ 过渡动画：使用cubic-bezier缓动函数
   - ✅ 响应式设计：PC/平板/手机三档断点
   - ✅ 微交互：箭头移动、按钮缩放、颜色渐变

7. 布局策略
   - ✅ Hero Section：全宽渐变背景 + 左右分栏
   - ✅ 推荐信息：横向滚动容器
   - ✅ 主内容：双栏布局（70%主内容 + 30%侧边栏）
   - ✅ 信息网格：自适应网格，根据屏幕调整列数
   - ✅ 侧边栏：固定宽度，堆叠式小部件

========================================
验收标准
========================================

1. 数据库使用
   - 必须使用my_information表存储信息
   - 必须使用my_member表存储用户
   - 必须使用my_category表存储分类
   - 必须使用my_info_img表存储图片
   - 必须使用my_comment表存储评论
   - 不得随意修改数据库结构

2. 功能完整性
   - 所有页面可以正常访问
   - 用户注册登录功能正常
   - 信息发布功能正常
   - 信息浏览功能正常
   - 评论功能正常
   - 后台管理功能正常

3. 用户体验
   - 页面加载速度<3秒
   - 表单验证友好
   - 错误提示清晰
   - 操作反馈及时

4. 兼容性
   - 支持主流浏览器
   - 响应式设计正常
   - 移动端体验良好

5. 安全性
   - 无SQL注入漏洞
   - 无XSS漏洞
   - 文件上传安全
   - 密码加密存储

========================================
注意事项
========================================

1. 数据库操作
   - 必须使用预处理语句防止SQL注入
   - 合理使用索引（id, catid, userid等字段已有索引）
   - 注意事务处理
   - 不得随意修改数据库结构

2. 字段使用
   - my_information表必须使用：id, title, catid, catname, areaid, content, userid, contact_who, tel, price, img_path, hit, begintime
   - my_member表必须使用：id, userid, userpwd, email, tel, levelid, money_own, credit, per_certify, com_certify, status
   - my_category表必须使用：catid, catname, parentid, catorder, icon
   - my_info_img表必须使用：path, prepath, infoid
   - my_comment表必须使用：userid, content, pubtime, typeid, type

3. 代码规范
   - 遵循PSR编码规范
   - 添加必要的注释
   - 代码结构清晰

4. 文件管理
   - 图片上传路径安全
   - 生成缩略图（使用my_info_img的prepath字段）
   - 定期清理无用文件

5. 用户体验
   - 避免使用alert
   - 使用友好的提示方式
   - 操作反馈及时

========================================
输出要求
========================================

完成任务后，生成一份详细的完成报告，包括：
- 已完成的功能列表
- 文件清单（按类型分类）
- 技术实现说明
- 数据库使用说明（详细说明每个表的使用情况）
- 数据库操作示例代码
- 配置说明
- 测试报告
- 部署说明
- 注意事项和限制说明
- 后续优化建议

报告文件名：信息发布平台完成报告.md

========================================
核心要求总结
========================================
✅ 所有功能必须基于目录下的mysql文件的数据库结构开发
✅ 必须使用my_information表存储信息数据 my_information 带图片链接的信息 img.src使用外部链接
✅ 必须使用my_member表存储用户数据
✅ 必须使用my_category表存储分类数据
✅ 必须使用my_info_img表存储图片数据
✅ 必须使用my_comment表存储评论数据
✅ 不得随意修改数据库结构
✅ 必须充分利用已有字段和表关系
✅ 所有数据库操作必须使用预处理语句
✅ 必须正确使用表之间的关联关系
✅ 公司信息录入数据库 站点信息不得使用硬编码 要从数据库渲染
✅ 备案号外链到  https://beian.miit.gov.cn/

========================================
前端设计与开发规范（专业开发角度）
========================================

【设计原则】
1. 多样化设计：不使用单一配色，参考多个参考网站（xzxingluo.cn、68design.net、ainote.ahjxabk.com、xiaoyuer.com）
2. 现代化布局：采用双栏、三栏、网格等多种布局方式，避免单一死板
3. 交互设计：悬停动画、滚动效果、过渡动画等微交互
4. 响应式设计：PC/平板/手机三档断点（1024px、768px、480px）
5. 视觉层次：使用阴影、圆角、渐变等元素营造层次感

【配色系统】
- 主色调：青绿色渐变（#00d2d3 → #00b894）- 清新感，用于主按钮、链接
- 辅助色：橙粉色渐变（#ff9f43 → #fd79a8）- 温暖感，用于价格、标签
- 第三色调：深蓝色渐变（#0984e3 → #6c5ce7）- 专业感，用于信息、图标
- 功能色：成功绿、警告橙、危险红、信息蓝
- 中性色：5级灰度（#2d3436、#636e72、#b2bec3、#e9ecef、#f8f9fa）

【布局系统】
1. Hero Section：全宽渐变背景 + 左右分栏（左文案右统计）
2. 横向滚动区：推荐信息横向滚动卡片
3. 双栏布局：主内容（70%）+ 侧边栏（30%）
4. 网格布局：自适应网格，PC端2列，平板1列，手机1列
5. 卡片组件：统一圆角（20px）、阴影（md级别）、悬停效果

【组件设计】
1. 导航栏：
   - 仅显示logo.png，不显示公司名称
   - 透明背景 + 毛玻璃效果
   - 悬停时显示下划线动画

2. 信息卡片：
   - 图片200px高度，悬停放大1.08倍
   - 叠加层显示浏览量
   - 徽章显示置顶/推荐标签
   - 内容区显示标题、分类、时间、价格、摘要

3. 侧边栏小部件：
   - 热门排行：前三名使用彩色数字徽章
   - 分类列表：图标 + 文字链接
   - CTA卡片：渐变背景 + 白色按钮

4. 按钮系统：
   - 主按钮：渐变背景 + 白色文字 + 阴影
   - 次要按钮：白色背景 + 边框 + 彩色文字
   - 悬停效果：上浮2px + 阴影加深

5. 图标系统：
   - ⚠️ 使用SVG矢量图标，不使用emoji
   - 图标文件位置：/images/icons.svg
   - 使用方法：
     ```html
     <svg class="icon-svg" width="48" height="48">
         <use href="#icon-name"></use>
     </svg>
     ```
   - 平台优势图标：
     * #icon-rocket：快速发布
     * #icon-users：海量用户
     * #icon-bulb：智能推荐
     * #icon-shield：安全可靠
   - CSS样式：
     ```css
     .feature-icon {
         display: flex;
         align-items: center;
         justify-content: center;
         color: var(--primary-color);
     }
     .icon-svg {
         width: 48px;
         height: 48px;
         stroke: currentColor;
     }
     ```

【动画系统】
1. 过渡：使用cubic-bezier(0.4, 0, 0.2, 1)缓动函数
2. 悬停：卡片上浮4px，图片放大1.08倍，箭头移动4px
3. 滚动：横向滚动容器美化滚动条
4. 加载：淡入动画（opacity 0→1, translateY 20px→0）

【响应式断点】
- PC：>1024px（默认设计稿尺寸）
- 平板：768px-1024px（单栏布局，侧边栏2列）
- 手机：<768px（单栏布局，全宽卡片，Hero标题缩小）

【CSS架构】
- 使用CSS变量定义设计token
- BEM命名规范（.info-card、.info-card__title）
- 工具类系统（.text-primary、.bg-secondary）
- 媒体查询优先级（mobile-first）

【性能优化】
- 图片懒加载（loading="lazy"）
- CSS压缩
- 避免使用内联样式
- 使用transform和opacity实现动画（GPU加速）

【可访问性】
- 语义化HTML标签
- ARIA属性支持
- 键盘导航支持
- 颜色对比度符合WCAG 2.1标准

【浏览器兼容性】
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- IE11（降级支持）

【开发工具】
- CSS预处理器（可选）：Sass/Less
- 代码规范：ESLint + Stylelint
- 构建工具（可选）：Webpack/Vite
- 版本控制：Git

【设计资源】
- 图标：Font Awesome / Material Icons
- 字体：Google Fonts（Inter、Roboto）
- 图片占位符：/images/placeholder.jpg
- Logo：/images/logo.png
- Favicon：/images/favicon.ico

========================================
数据库配置管理规范
========================================

【my_config表字段】
必须配置以下站点信息到my_config表：
- site_name: 网站名称
- site_url: 网站URL
- site_title: 网站标题
- site_keywords: SEO关键词
- site_description: SEO描述
- site_logo: Logo路径
- site_favicon: Favicon路径
- company_name: 公司名称
- icp_number: 备案号
- icp_url: 备案查询URL
- company_address: 公司地址
- company_phone: 联系电话
- company_email: 电子邮箱
- site_open: 网站开关
- site_register: 注册开关
- site_login: 登录开关
- info_publish_price: 信息发布价格
- info_upgrade_list_price: 列表置顶价格
- info_upgrade_index_price: 首页置顶价格
- member_discount_rate: 会员折扣率

【my_about表必填内容】
必须有以下内容，没有则杜撰：
- 平台简介：介绍平台定位、功能、优势
- 联系方式：公司名称、地址、电话、邮箱、备案号
- 隐私政策：信息收集、使用、共享、安全说明
- 服务协议：用户权利、义务、免责条款
- 收费标准：信息发布费4.98元/条，推广服务费30元/天
- 必须要有 平台简介 联系方式 隐私政策 服务协议 收费标准 没有则杜撰 收费标准默认为发布信息收费 逻辑要同步实现 

【数据库更新脚本】
- update_complete.sql：完整的数据库更新脚本
- update_config.sql：仅更新my_config表
- update_company_info.sql：仅更新公司信息

【执行顺序】
1. 导入初始数据库：mysql -u root -p bwicp < bwicp.sql
2. 更新配置信息：mysql -u root -p bwicp < update_complete.sql
3. 验证数据：检查my_config和my_about表是否有正确数据

========================================
前端开发检查清单
========================================

【设计检查】
- ✅ 导航栏只显示logo，不显示公司名称
- ✅ 配色多样化（青绿、橙粉、深蓝三色调）
- ✅ Hero Banner有主标题、副标题、两个CTA按钮
- ✅ 推荐信息横向滚动
- ✅ 双栏布局（主内容+侧边栏）
- ✅ 信息卡片网格布局
- ✅ 侧边栏有热门排行、分类列表、CTA卡片
- ✅ 平台优势4个卡片
- ✅ 使用SVG矢量图标（不使用emoji）
- ✅ SVG图标正确引用（/images/icons.svg）
- ✅ 图标颜色正确（使用currentColor）

【交互检查】
- ✅ 卡片悬停上浮效果
- ✅ 图片悬停放大效果
- ✅ 按钮悬停效果
- ✅ 横向滚动美化滚动条
- ✅ 过渡动画流畅

【响应式检查】
- ✅ PC端（>1024px）：双栏布局，2列网格
- ✅ 平板端（768-1024px）：单栏布局，侧边栏2列
- ✅ 手机端（<768px）：单栏布局，全宽卡片

【功能检查】
- ✅ 导航栏链接正确
- ✅ 搜索框可用
- ✅ 分类导航显示图标
- ✅ 信息卡片链接到详情页
- ✅ 侧边栏链接正确
- ✅ CTA按钮跳转到发布页

【性能检查】
- ✅ 图片懒加载
- ✅ CSS文件压缩
- ✅ 无内联样式
- ✅ 动画使用GPU加速

【可访问性检查】
- ✅ 语义化HTML
- ✅ 图片alt属性
- ✅ 链接title属性
- ✅ 颜色对比度达标

========================================
### 问题1：分类不显示
**原因：** if_view字段值为空字符串`''`，查询`WHERE if_view = 1`无法匹配
**解决：** `UPDATE my_category SET if_view = 1;`
**⚠️ 导入SQL后立即检查if_view字段值**

### 问题2：联系方式页面显示为空
**原因：** 使用`strpos`查找"名称："后，下一个字符是`<`导致解析失败
**解决：** 使用`preg_match('/<strong>名称：<\/strong>\s*([^<]+)/', $content, $matches)`
**⚠️ 解析HTML必须用正则表达式，不能用字符串查找**

### 问题3：发布信息没有收费逻辑
**原因：** 没有检查用户余额和扣除费用
**解决：**
```php
$publishPrice = floatval(getConfig('info_publish_price', 4.98));
if (!$editId && $publishPrice > 0 && $userInfo['money_own'] < $publishPrice) {
    showMessage('余额不足，请先充值', 'error', 'user.php?action=deposit');
}
if (!$editId && $publishPrice > 0) {
    db()->update('my_member', ['money_own' => $userInfo['money_own'] - $publishPrice], 'userid = ?', [$username]);
}
```
**⚠️ 所有收费功能必须检查余额，编辑模式不收费**

### 问题4：导航栏用户信息区域没有垂直居中
**原因：** CSS样式冲突，`.user-info`未限定父元素
**解决：** 改为`.user-page .user-info { ... }`限定父元素
**⚠️ CSS命名使用BEM规范，避免命名冲突**

### 问题5：my_about表dir_typename字段值不正确
**原因：** dir_typename字段值是数字，不是字符串
**解决：** `UPDATE my_about SET dir_typename = 'privacy' WHERE typename = '隐私政策';`
**⚠️ 字符串匹配时确保两边数据类型一致**

### 问题6：sessions目录不存在导致session错误
**原因：** PHP session_save_path指向不存在的目录
**解决：** `mkdir sessions`
**⚠️ 项目启动时检查必需目录是否存在**

### 问题7：my_about表中旧公司名称未更新
**原因：** 初始数据包含旧公司名称，只更新了"联系方式"记录
**解决：** 全局搜索`SELECT typename FROM my_about WHERE content LIKE '%旧公司名%'`并替换
**⚠️ 更新公司信息必须检查所有包含公司名称的记录**

### 问题8：分类导航显示父分类
**原因：** 查询时没有过滤parentid，导致父分类也显示
**解决：** 添加`AND parentid > 0`过滤父分类
**⚠️ 全局检查所有分类查询，使用grep搜索`SELECT.*FROM my_category.*WHERE if_view`**

### 问题9：my_information表的begintime字段时间格式错误
**原因：** begintime是int(11)存储Unix时间戳，不能用date生成日期字符串
**解决：** 使用`mktime($h, $m, $s, $m, $d, $y)`生成时间戳，不是date
**⚠️ int类型时间字段必须用mktime，datetime类型才用date**

### 数据库初始化检查清单
1. `mysql -u root -p bwicp < bwicp.sql`
2. `UPDATE my_category SET if_view = 1;`
3. 执行`fix_db.php`
4. `mkdir sessions`
5. 执行`fix_old_company.php`
6. 验证数据完整性

### 开发前检查清单
1. 检查`my_category`表if_view字段
2. 检查`my_about`表dir_typename字段
3. 检查`my_config`表站点配置
4. 检查sessions目录
5. 全局搜索分类查询：`grep -r "SELECT.*FROM my_category.*WHERE if_view" --include="*.php"`

**核心原则：**
- ⚠️ 更新公司信息必须检查所有包含公司名称的记录
- ⚠️ 使用LIKE搜索查找所有包含旧公司名称的记录
- ⚠️ 查询分类时必须根据业务需求过滤父分类
- ⚠️ 分类过滤是全局性问题，必须检查所有PHP文件
- ⚠️ 修改分类查询后必须全面测试
### 问题10：数据库备份失败
**原因：** my_menu表不存在，mysqldump默认锁表导致错误
**解决：** 使用`--skip-lock-tables`和`--force`参数，检查文件大小（>1KB）判断成功
**脚本：** `backup_database.php`
**执行：** `php backup_database.php`
**恢复：** `mysql -u root -p bwicp < bwicp_backup_YYYYMMDD_HHMMSS.sql`
**⚠️ 备份文件大小应>1KB，否则可能只包含错误信息**

### 问题11：评论审核功能缺失
**原因：** 提交后立即显示，没有审核流程
**数据：** comment_level字段：0=待审核，1=已审核
**解决：**
- 提交时设置`comment_level = 0`，提示"等待审核"
- 查询时添加`AND comment_level = 1`，只显示已审核
- 后台需提供审核功能（待实现）
**⚠️ 查询评论必须过滤comment_level = 1，避免显示未审核内容**
