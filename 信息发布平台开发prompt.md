# 信息发布平台开发任务说明
========================================
网站基本信息
========================================
logo: logo.png
favicon: favicon.ico
公司名称: 北京宣锦科技有限公司
备案号: 京ICP备2024076613号-8
公司地址: 深圳市宝安区西乡街道河东社区富瑰路富瑰园C栋103
联系电话: 15363965389
电子邮箱: 3480015716@qq.com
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
基于 http://xzxingluo.cn/ 的分析：
1. 首页展示最新发布的信息列表
2. 信息卡片展示：图片、标题、分类、发布方、发布时间、热度
3. 分类清晰：图标设计、平面设计、景观设计、动漫设计、服装设计等
4. 简洁的卡片式布局，信息密度适中
5. 图片预览功能
6. 用户可以发布、浏览信息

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

21. my_config - 配置表
    - 字段：description, value, type
    - 使用场景：系统配置存储

========================================
数据库操作规范（必须遵循）
========================================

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
   - Logo和网站名称
   - 主导航：首页、发布信息、个人中心、帮助中心
   - 分类导航（查询my_category表，使用catid, catname, icon字段）
   - 搜索框
   - 登录/注册或用户信息（查询my_member表）

2. 首页布局
   - 顶部Banner/轮播图
   - 分类导航区（查询my_category，使用icon字段显示图标）
   - 最新信息列表（查询my_information，使用title, catname, img_path, begintime, hit字段）
   - 热门信息/推荐信息
   - 统计数据展示（统计my_information和my_member表）
   - 公告（查询my_announce表）

3. 信息卡片设计
   - 左侧图片（查询my_info_img，使用prepath字段）
   - 右侧信息区
   - 标题（使用my_information.title字段，ifbold字段控制加粗）
   - 分类标签（使用my_information.catname字段）
   - 发布方（查询my_member表，使用tname字段）
   - 信息热度/浏览量（使用my_information.hit字段）
   - 发布时间（使用my_information.begintime字段）

4. 信息详情页
   - 大图展示（查询my_info_img）
   - 信息标题（my_information.title）
   - 发布时间、浏览量（my_information.begintime, hit）
   - 发布者信息（查询my_member，使用tname, per_certify, com_certify字段）
   - 联系方式（my_information.contact_who, tel）
   - 信息内容（my_information.content）
   - 图片轮播（查询my_info_img）
   - 相关推荐（查询my_information同分类信息）
   - 评论区（查询my_comment）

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

✅ 所有功能必须基于scticp.sql数据库结构开发
✅ 必须使用my_information表存储信息数据
✅ 必须使用my_member表存储用户数据
✅ 必须使用my_category表存储分类数据
✅ 必须使用my_info_img表存储图片数据
✅ 必须使用my_comment表存储评论数据
✅ 不得随意修改数据库结构
✅ 必须充分利用已有字段和表关系
✅ 所有数据库操作必须使用预处理语句
✅ 必须正确使用表之间的关联关系
