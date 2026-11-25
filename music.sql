-- ============================================================
-- 在线音乐网站 数据库脚本
-- 数据库：music
-- 说明：包含完整表结构 + 充足的测试数据（创建时间分布在最近30天）
-- ============================================================

DROP DATABASE IF EXISTS music;
CREATE DATABASE music DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE music;

-- ------------- 角色表 -------------
CREATE TABLE sys_role (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  code VARCHAR(50) UNIQUE NOT NULL,
  remark VARCHAR(255),
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO sys_role (id, name, code, remark, create_time) VALUES
(1, '超级管理员', 'admin', '拥有所有权限', '2026-04-01 10:00:00'),
(2, '运营管理员', 'manager', '内容运营管理员', '2026-04-05 11:30:00'),
(3, '普通用户', 'user', '前台普通用户', '2026-04-10 09:15:00');

-- ------------- 菜单表 -------------
CREATE TABLE sys_menu (
  id INT PRIMARY KEY AUTO_INCREMENT,
  parent_id INT DEFAULT 0,
  name VARCHAR(50) NOT NULL,
  path VARCHAR(100),
  icon VARCHAR(50),
  sort INT DEFAULT 0,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO sys_menu (id, parent_id, name, path, icon, sort, create_time) VALUES
(1,  0, '数据看板',     '/admin/dashboard', 'DataAnalysis', 1,  '2026-04-01 10:00:00'),
(2,  0, '音乐管理',     '',                 'Headset',      2,  '2026-04-01 10:01:00'),
(3,  2, '分类管理',     '/admin/category',  'Menu',         1,  '2026-04-01 10:02:00'),
(4,  2, '歌手管理',     '/admin/singer',    'User',         2,  '2026-04-01 10:03:00'),
(5,  2, '歌曲管理',     '/admin/song',      'VideoPlay',    3,  '2026-04-01 10:04:00'),
(6,  2, '歌单管理',     '/admin/playlist',  'Notebook',     4,  '2026-04-01 10:05:00'),
(7,  0, '互动管理',     '',                 'ChatDotRound', 3,  '2026-04-01 10:06:00'),
(8,  7, '评论管理',     '/admin/comment',   'ChatLineRound',1,  '2026-04-01 10:07:00'),
(9,  0, '运营管理',     '',                 'PictureFilled',4,  '2026-04-01 10:08:00'),
(10, 9, '轮播图管理',   '/admin/banner',    'Picture',      1,  '2026-04-01 10:09:00'),
(11, 0, '系统管理',     '',                 'Setting',      5,  '2026-04-01 10:10:00'),
(12, 11,'用户管理',     '/admin/user',      'UserFilled',   1,  '2026-04-01 10:11:00'),
(13, 11,'角色管理',     '/admin/role',      'Avatar',       2,  '2026-04-01 10:12:00'),
(14, 11,'菜单管理',     '/admin/menu',      'Operation',    3,  '2026-04-01 10:13:00');

-- ------------- 角色-菜单 关联 -------------
CREATE TABLE sys_role_menu (
  id INT PRIMARY KEY AUTO_INCREMENT,
  role_id INT NOT NULL,
  menu_id INT NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- admin 拥有所有菜单
INSERT INTO sys_role_menu (role_id, menu_id) VALUES
(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),(1,9),(1,10),(1,11),(1,12),(1,13),(1,14);
-- manager 拥有除"系统管理"外的菜单
INSERT INTO sys_role_menu (role_id, menu_id) VALUES
(2,1),(2,2),(2,3),(2,4),(2,5),(2,6),(2,7),(2,8),(2,9),(2,10);

-- ------------- 用户表 -------------
CREATE TABLE sys_user (
  id INT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  nickname VARCHAR(50),
  avatar VARCHAR(255),
  gender VARCHAR(10) DEFAULT '未知',
  birthday VARCHAR(20),
  signature VARCHAR(255),
  phone VARCHAR(20),
  email VARCHAR(100),
  role_id INT,
  status INT DEFAULT 1,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 注：所有测试账号密码统一为 123456 （bcrypt 哈希）
INSERT INTO sys_user (username, password, nickname, avatar, gender, birthday, signature, phone, email, role_id, status, create_time) VALUES
('admin',   '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '超级管理员', NULL, '男', '1990-01-01', '系统超级管理员', '13800000001', 'admin@music.com', 1, 1, '2026-04-01 09:00:00'),
('manager', '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '运营小张', NULL, '女', '1995-05-15', '内容运营负责人', '13800000002', 'manager@music.com', 2, 1, '2026-04-05 10:30:00'),
('zhangsan',  '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '张三',   NULL, '男', '1998-03-12', '热爱音乐的少年', '13900000001', 'zs@qq.com',  3, 1, '2026-04-02 14:20:00'),
('lisi',      '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '李四',   NULL, '男', '1996-07-20', '摇滚永不灭',     '13900000002', 'ls@qq.com',  3, 1, '2026-04-03 16:40:00'),
('wangwu',    '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '王五',   NULL, '女', '1999-11-02', '民谣治愈一切',   '13900000003', 'ww@qq.com',  3, 1, '2026-04-06 09:00:00'),
('zhaoliu',   '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '赵六',   NULL, '男', '1997-04-25', '电子音乐爱好者', '13900000004', 'zl@qq.com',  3, 1, '2026-04-08 11:30:00'),
('sunqi',     '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '孙七',   NULL, '女', '2000-02-14', '一首歌一段故事', '13900000005', 'sq@qq.com',  3, 1, '2026-04-10 19:00:00'),
('zhouba',    '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '周八',   NULL, '男', '1995-09-09', '随意听歌',       '13900000006', 'zb@qq.com',  3, 1, '2026-04-12 08:10:00'),
('wujiu',     '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '吴九',   NULL, '女', '1994-12-30', '古风迷',         '13900000007', 'wj@qq.com',  3, 1, '2026-04-14 13:25:00'),
('zhengshi',  '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '郑十',   NULL, '男', '1993-06-18', '欧美流行控',     '13900000008', 'zs2@qq.com', 3, 1, '2026-04-16 22:00:00'),
('chenyi',    '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '陈一',   NULL, '女', '2001-08-08', '安静地听歌',     '13900000009', 'cy@qq.com',  3, 1, '2026-04-18 15:45:00'),
('liner',     '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '林二',   NULL, '男', '1998-10-10', '听歌写代码',     '13900000010', 'le@qq.com',  3, 1, '2026-04-20 10:00:00'),
('huangsan',  '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '黄三',   NULL, '女', '1996-01-22', '日系治愈',       '13900000011', 'hs@qq.com',  3, 1, '2026-04-22 12:00:00'),
('xusi',      '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '徐四',   NULL, '男', '1992-03-03', '老炮儿一枚',     '13900000012', 'xs@qq.com',  3, 1, '2026-04-24 18:30:00'),
('songwu',    '$2b$12$aUjT0YTh84ZOmuKPeG7ej.NyN5Jd/9LvaODp1PO.RvAdKsNEmuAp6', '宋五',   NULL, '女', '1997-05-05', '随便听听',       '13900000013', 'sw@qq.com',  3, 0, '2026-04-26 21:20:00');

-- ------------- 分类表 -------------
CREATE TABLE tb_category (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  sort INT DEFAULT 0,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_category (name, sort, create_time) VALUES
('华语', 1, '2026-04-01 10:00:00'),
('流行', 2, '2026-04-02 11:20:00'),
('摇滚', 3, '2026-04-04 09:30:00'),
('民谣', 4, '2026-04-06 13:00:00'),
('电子', 5, '2026-04-08 16:10:00'),
('古风', 6, '2026-04-10 19:25:00'),
('欧美', 7, '2026-04-12 08:40:00'),
('日韩', 8, '2026-04-14 22:50:00');

-- ------------- 歌手表 -------------
CREATE TABLE tb_singer (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  avatar VARCHAR(255),
  gender VARCHAR(10),
  region VARCHAR(50),
  intro TEXT,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_singer (name, avatar, gender, region, intro, create_time) VALUES
('周杰伦', NULL, '男', '中国台湾', '华语乐坛天王，唱作俱佳，被誉为新世纪流行音乐风向标。',           '2026-04-01 10:00:00'),
('林俊杰', NULL, '男', '新加坡', '才华横溢的华语流行歌手，创作型音乐人。',                          '2026-04-02 12:30:00'),
('邓紫棋', NULL, '女', '中国香港', 'G.E.M.，国际化创作型唱跳歌手。',                                '2026-04-03 15:20:00'),
('陈奕迅', NULL, '男', '中国香港', '粤语流行天王，多次获得金曲奖。',                               '2026-04-05 18:00:00'),
('五月天', NULL, '组合', '中国台湾', '华语摇滚国民乐团，热血与情怀的代表。',                       '2026-04-07 09:40:00'),
('赵雷',   NULL, '男', '中国大陆', '民谣歌手，《成都》代表作。',                                  '2026-04-09 11:15:00'),
('华晨宇', NULL, '男', '中国大陆', '内地新生代实力派歌手。',                                      '2026-04-11 14:25:00'),
('Taylor Swift', NULL, '女', '美国', '美国流行音乐天后，多次获得格莱美奖。',                       '2026-04-13 16:50:00'),
('Adele',  NULL, '女', '英国', '灵魂歌后，嗓音磁性深邃。',                                        '2026-04-15 20:10:00'),
('IU',     NULL, '女', '韩国', '韩国国民妹妹，唱作型歌手。',                                       '2026-04-17 22:00:00'),
('米津玄师', NULL, '男', '日本', '日本人气唱作人，《Lemon》风靡全球。',                            '2026-04-19 08:30:00'),
('许嵩',   NULL, '男', '中国大陆', '独立音乐唱作人，古风流行代表。',                              '2026-04-21 10:50:00');

-- ------------- 歌曲表 -------------
CREATE TABLE tb_song (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  cover VARCHAR(255),
  url VARCHAR(255),
  singer_id INT,
  category_id INT,
  lyric TEXT,
  play_count BIGINT DEFAULT 0,
  duration VARCHAR(20),
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_song (name, cover, url, singer_id, category_id, lyric, play_count, duration, create_time) VALUES
('稻香',         NULL, NULL, 1,  1, '对这个世界如果你有太多的抱怨\n跌倒了就不敢继续往前走\n为什么人要这么的脆弱堕落',                                                 12500, '03:43', '2026-04-01 10:00:00'),
('七里香',       NULL, NULL, 1,  1, '窗外的麻雀 在电线杆上多嘴\n你说这一句 很有夏天的感觉',                                                                       9800,  '04:59', '2026-04-02 11:00:00'),
('夜曲',         NULL, NULL, 1,  2, '一群嗜血的蚂蚁 被腐肉所吸引\n我面无表情 看孤独的风景',                                                                       7600,  '03:46', '2026-04-03 14:00:00'),
('江南',         NULL, NULL, 2,  1, '风到这里就是粘 粘住过客的思念\n雨到了这里缠成线 缠着我们留恋人世间',                                                         8400,  '04:50', '2026-04-04 09:30:00'),
('修炼爱情',     NULL, NULL, 2,  2, '凭着一句话 一辈子坚持着\n要给你的承诺 兑现也兑现了',                                                                         5500,  '04:43', '2026-04-05 16:20:00'),
('泡沫',         NULL, NULL, 3,  2, '阳光下的泡沫 是彩色的\n就像被骗的我 是幸福的',                                                                                 11200, '04:34', '2026-04-06 18:10:00'),
('光年之外',     NULL, NULL, 3,  2, '感受停在我发端的指尖\n如何瞬间冻结时间',                                                                                       15600, '03:55', '2026-04-07 20:45:00'),
('十年',         NULL, NULL, 4,  1, '如果那两个字没有颤抖 我不会发现 我难受\n怎么说出口 也不过是分手',                                                            13400, '03:25', '2026-04-08 08:00:00'),
('爱情转移',     NULL, NULL, 4,  1, '徘徊过多少橱窗\n住过多少旅馆\n才会觉得分离 也并不冤枉',                                                                       6800,  '04:34', '2026-04-09 10:20:00'),
('倔强',         NULL, NULL, 5,  3, '当我和世界不一样 那就让我不一样\n坚持对我来说 就是以刚克刚',                                                                  9200,  '04:21', '2026-04-10 12:15:00'),
('突然好想你',   NULL, NULL, 5,  3, '最怕空气突然安静 最怕朋友突然的关心\n最怕回忆突然翻滚绞痛着不平息',                                                            10500, '05:51', '2026-04-11 14:50:00'),
('成都',         NULL, NULL, 6,  4, '让我掉下眼泪的 不止昨夜的酒\n让我依依不舍的 不止你的温柔',                                                                  18900, '05:29', '2026-04-12 09:30:00'),
('南方姑娘',     NULL, NULL, 6,  4, '南方姑娘 你的话不多 但说话的样子很温柔',                                                                                       7200,  '04:33', '2026-04-13 11:40:00'),
('烟火里的尘埃', NULL, NULL, 7,  1, '只要我能够 就一定要走 远离琐碎的生活\n奔向梦中天地阔',                                                                       8600,  '04:04', '2026-04-14 13:20:00'),
('齐天',         NULL, NULL, 7,  1, '飞檐上的小怪兽 凝望远方眼中带忧',                                                                                              4900,  '04:50', '2026-04-15 15:00:00'),
('Love Story',   NULL, NULL, 8,  7, 'We were both young when I first saw you\nI close my eyes and the flashback starts',                                          22000, '03:55', '2026-04-16 17:00:00'),
('Blank Space',  NULL, NULL, 8,  7, 'Nice to meet you, where you been?\nI could show you incredible things',                                                       19800, '03:51', '2026-04-17 19:30:00'),
('Hello',        NULL, NULL, 9,  7, 'Hello, it is me\nI was wondering if after all these years youd like to meet',                                                25400, '04:55', '2026-04-18 21:00:00'),
('Someone Like You', NULL, NULL, 9, 7, 'I heard that you are settled down\nThat you found a girl and you are married now',                                         28100, '04:45', '2026-04-19 22:30:00'),
('好日子',       NULL, NULL, 10, 8, '什么都不要问 什么都不要说\n喜欢一个人 就给一束花',                                                                              6100,  '03:30', '2026-04-20 09:50:00'),
('夜信',         NULL, NULL, 10, 8, '深夜的信件 寄给远方的你',                                                                                                       3300,  '03:48', '2026-04-21 11:20:00'),
('Lemon',        NULL, NULL, 11, 8, '夢ならばどれほどよかったでしょう\n未だにあなたのことを夢にみる',                                                              16700, '04:15', '2026-04-22 13:40:00'),
('Flamingo',     NULL, NULL, 11, 8, '宵闇 の 中 を 駆ける 心',                                                                                                       5400,  '03:46', '2026-04-23 15:15:00'),
('断桥残雪',     NULL, NULL, 12, 6, '寻不到花的折翼枯叶蝶\n永远眠在最后一个秋天',                                                                                  9600,  '04:24', '2026-04-24 17:30:00'),
('庐州月',       NULL, NULL, 12, 6, '儿时凿壁偷了谁家的光\n宿昔不梳 一苦十年寒窗',                                                                                  7800,  '04:35', '2026-04-25 19:00:00'),
('青花瓷',       NULL, NULL, 1,  6, '素胚勾勒出青花笔锋浓转淡\n瓶身描绘的牡丹一如你初妆',                                                                          21000, '03:58', '2026-04-26 21:30:00'),
('告白气球',     NULL, NULL, 1,  2, '塞纳河畔 左岸的咖啡\n我手一杯 品尝你的美',                                                                                       17600, '03:35', '2026-04-27 09:00:00'),
('夜空中最亮的星', NULL, NULL, 5, 3, '夜空中最亮的星 能否听清\n那仰望的人 心底的孤独和叹息',                                                                          14500, '04:13', '2026-04-28 11:00:00'),
('小苹果',       NULL, NULL, 7, 2, '我种下一颗种子 终于长出了果实\n今天是个伟大日子',                                                                              4400,  '03:43', '2026-04-28 18:30:00'),
('See You Again', NULL, NULL, 8, 7, 'It is been a long day without you, my friend\nAnd I will tell you all about it when I see you again',                          23700, '03:49', '2026-04-29 08:45:00');

-- ------------- 歌单表 -------------
CREATE TABLE tb_playlist (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  cover VARCHAR(255),
  description TEXT,
  user_id INT,
  play_count BIGINT DEFAULT 0,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_playlist (name, cover, description, user_id, play_count, create_time) VALUES
('华语经典回忆杀',     NULL, '收录华语乐坛经典作品，让你回到那个青春岁月。',         1, 32100, '2026-04-02 10:00:00'),
('深夜情歌精选',       NULL, '一个人深夜独处时听的歌，治愈系。',                     1, 21500, '2026-04-04 12:30:00'),
('燃爆运动节奏',       NULL, '运动健身必备播放清单，激发你的肾上腺素。',             2, 17800, '2026-04-06 15:40:00'),
('民谣慢生活',         NULL, '关于远方与故乡的故事，民谣的味道。',                   3, 14500, '2026-04-08 18:00:00'),
('欧美流行 Top 50',    NULL, '欧美流行音乐排行精选。',                                4, 27300, '2026-04-10 09:20:00'),
('日系治愈系',         NULL, '日系小清新治愈系歌单。',                                5, 12800, '2026-04-13 11:10:00'),
('古风韵律',           NULL, '中国风、古风音乐合集。',                                6, 9900,  '2026-04-15 13:30:00'),
('摇滚不死',           NULL, '热血摇滚精选。',                                        7, 11200, '2026-04-17 16:00:00'),
('入眠催眠曲',         NULL, '钢琴轻音乐助眠歌单。',                                  8, 8400,  '2026-04-20 22:15:00'),
('开车路上的歌单',     NULL, '长途自驾必备好歌。',                                    9, 15600, '2026-04-23 08:00:00'),
('校园民谣回忆录',     NULL, '校园里的青春回忆。',                                    10,7100,  '2026-04-25 14:00:00'),
('周末轻音乐',         NULL, '周末舒缓时光。',                                        2, 6300,  '2026-04-27 10:30:00');

-- ------------- 歌单歌曲关联 -------------
CREATE TABLE tb_playlist_song (
  id INT PRIMARY KEY AUTO_INCREMENT,
  playlist_id INT NOT NULL,
  song_id INT NOT NULL,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_playlist_song (playlist_id, song_id, create_time) VALUES
(1,1,'2026-04-02 10:05:00'),(1,2,'2026-04-02 10:06:00'),(1,4,'2026-04-02 10:07:00'),(1,8,'2026-04-02 10:08:00'),(1,9,'2026-04-02 10:09:00'),(1,26,'2026-04-02 10:10:00'),
(2,3,'2026-04-04 12:31:00'),(2,5,'2026-04-04 12:32:00'),(2,6,'2026-04-04 12:33:00'),(2,11,'2026-04-04 12:34:00'),
(3,7,'2026-04-06 15:41:00'),(3,10,'2026-04-06 15:42:00'),(3,28,'2026-04-06 15:43:00'),(3,29,'2026-04-06 15:44:00'),
(4,12,'2026-04-08 18:01:00'),(4,13,'2026-04-08 18:02:00'),(4,14,'2026-04-08 18:03:00'),
(5,16,'2026-04-10 09:21:00'),(5,17,'2026-04-10 09:22:00'),(5,18,'2026-04-10 09:23:00'),(5,19,'2026-04-10 09:24:00'),(5,30,'2026-04-10 09:25:00'),
(6,20,'2026-04-13 11:11:00'),(6,21,'2026-04-13 11:12:00'),(6,22,'2026-04-13 11:13:00'),(6,23,'2026-04-13 11:14:00'),
(7,24,'2026-04-15 13:31:00'),(7,25,'2026-04-15 13:32:00'),(7,26,'2026-04-15 13:33:00'),
(8,10,'2026-04-17 16:01:00'),(8,11,'2026-04-17 16:02:00'),(8,28,'2026-04-17 16:03:00'),
(9,5,'2026-04-20 22:16:00'),(9,12,'2026-04-20 22:17:00'),(9,22,'2026-04-20 22:18:00'),
(10,4,'2026-04-23 08:01:00'),(10,7,'2026-04-23 08:02:00'),(10,16,'2026-04-23 08:03:00'),(10,30,'2026-04-23 08:04:00'),
(11,1,'2026-04-25 14:01:00'),(11,12,'2026-04-25 14:02:00'),(11,14,'2026-04-25 14:03:00'),
(12,6,'2026-04-27 10:31:00'),(12,8,'2026-04-27 10:32:00'),(12,18,'2026-04-27 10:33:00');

-- ------------- 评论表 -------------
CREATE TABLE tb_comment (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT,
  song_id INT,
  content VARCHAR(500) NOT NULL,
  like_count INT DEFAULT 0,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_comment (user_id, song_id, content, like_count, create_time) VALUES
(3, 1, '稻香真的是我学生时代的回忆，每次听都很感动。',      125, '2026-04-03 14:30:00'),
(4, 1, '杰伦永远的神！',                                        88,  '2026-04-04 10:20:00'),
(5, 6, '泡沫破灭的那一刻才知道是骗局。',                        76,  '2026-04-06 19:50:00'),
(6, 7, '光年之外是青春的代名词。',                              210, '2026-04-07 21:30:00'),
(7, 8, '十年后的我，依然在听十年。',                            340, '2026-04-09 09:10:00'),
(8, 12, '成都让我想起了那座城市。',                             180, '2026-04-12 11:25:00'),
(9, 12, '成都是民谣里最温柔的存在。',                           95,  '2026-04-13 16:40:00'),
(10, 16, 'Love Story永远的经典！',                               130, '2026-04-16 18:30:00'),
(11, 18, 'Adele的嗓音真的太有故事感。',                         156, '2026-04-18 22:10:00'),
(12, 22, 'Lemon真的让人心碎。',                                  220, '2026-04-22 14:50:00'),
(13, 25, '青花瓷的歌词意境美翻了。',                            300, '2026-04-26 22:45:00'),
(14, 26, '告白气球简直是恋爱必听！',                            175, '2026-04-27 10:00:00'),
(3, 3, '夜曲的旋律一响起就让人沉浸。',                          60,  '2026-04-04 15:30:00'),
(4, 10, '倔强是五月天给我的勇气。',                             140, '2026-04-11 17:00:00'),
(5, 14, '华晨宇唱出了少年的烟火气。',                           75,  '2026-04-15 12:30:00'),
(6, 19, 'Someone Like You泪目。',                                190, '2026-04-20 23:00:00'),
(7, 24, '断桥残雪的古风韵味十足。',                             82,  '2026-04-25 18:00:00'),
(8, 28, '夜空中最亮的星 永远的青春。',                          115, '2026-04-29 09:30:00'),
(9, 5, '林俊杰的修炼爱情每次都听哭。',                          93,  '2026-04-06 11:30:00'),
(10, 30, 'See You Again 致敬保罗。',                            260, '2026-04-29 12:00:00');

-- ------------- 收藏表 -------------
CREATE TABLE tb_collect (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT,
  song_id INT,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_collect (user_id, song_id, create_time) VALUES
(3,1,'2026-04-04 10:00:00'),(3,7,'2026-04-08 19:30:00'),(3,12,'2026-04-13 21:00:00'),
(4,10,'2026-04-11 18:00:00'),(4,11,'2026-04-12 22:30:00'),(4,28,'2026-04-29 10:00:00'),
(5,6,'2026-04-07 09:00:00'),(5,14,'2026-04-16 13:30:00'),
(6,7,'2026-04-08 11:30:00'),(6,16,'2026-04-17 19:00:00'),
(7,8,'2026-04-10 09:30:00'),(7,12,'2026-04-13 14:30:00'),
(8,18,'2026-04-19 22:00:00'),(8,19,'2026-04-21 12:00:00'),
(9,22,'2026-04-23 11:30:00'),(9,25,'2026-04-27 16:00:00'),
(10,26,'2026-04-28 09:00:00'),(11,30,'2026-04-29 11:30:00'),
(12,1,'2026-04-15 21:00:00'),(13,12,'2026-04-22 14:30:00');

-- ------------- 评论点赞表（防止同一用户重复点赞） -------------
CREATE TABLE tb_comment_like (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT NOT NULL,
  comment_id INT NOT NULL,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uk_user_comment (user_id, comment_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ------------- 轮播图表 -------------
CREATE TABLE tb_banner (
  id INT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(100),
  image VARCHAR(255) NOT NULL,
  link VARCHAR(255),
  sort INT DEFAULT 0,
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO tb_banner (title, image, link, sort, create_time) VALUES
('华语经典回忆杀',  '/uploads/banner/banner1.jpg', '/playlist/1', 1, '2026-04-02 10:00:00'),
('欧美流行 Top 50', '/uploads/banner/banner2.jpg', '/playlist/5', 2, '2026-04-10 09:30:00'),
('日系治愈系',     '/uploads/banner/banner3.jpg', '/playlist/6', 3, '2026-04-13 11:30:00'),
('深夜情歌精选',   '/uploads/banner/banner4.jpg', '/playlist/2', 4, '2026-04-04 12:40:00'),
('燃爆运动节奏',   '/uploads/banner/banner5.jpg', '/playlist/3', 5, '2026-04-06 16:00:00');

-- ============================================================
-- 数据初始化完成
-- 默认账号：admin / 123456 （超级管理员）
--           manager / 123456 （运营管理员）
--           zhangsan / 123456 （普通用户，及其他普通用户）
-- ============================================================
