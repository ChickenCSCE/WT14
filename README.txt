战争雷霆 1.43.7.55
=====================================

怎么启动
--------
第一次启动时双击  \WT143\1-FIREWALL.cmd    并同意UAC窗口 后续启动无需点击此项
双击  \WT143\2-START.cmd     （不要用“以管理员身份运行”）
若报错 双击  \WT143\0-DIAG.cmd     再次尝试 2-START.cmd
启动成功后若未显示中文，退出后双击   \WT143\3-中文启动.cmd

窗口会依次打印：
   Firewall profiles are on. Verifying the block rules...
   Firewall rules look right. ...
   Network check passed: localhost works and Windows blocks the outside connection (10013).
   Starting War Thunder (PID xxxx)...
   LOCAL READY - you can log in now.

看到 LOCAL READY 后，在游戏里登录：
   邮箱：offline-test@example.invalid
   密码：test123

玩的时候别关那个黑色窗口。退出游戏请正常退（窗口 X 或游戏内退出），
脚本会自动：还原真实存档 -> 清理本副本残留进程 -> 按任意键结束。


常见坑
------
1) "Close War Thunder first"  -> 还有 aces.exe 在跑。关掉游戏窗口，或运行
   \WT143\cleanup-leftovers.ps1（只杀 \WT143\game 下的 aces.exe）
2) "No rule fully blocks outbound connections" -> 防火墙规则丢了。右键
   1-FIREWALL.cmd -> 以管理员身份运行。
3) 双击后窗口立刻消失 -> 先看 last-run.log；多半是 python/venv 被安全软件拦了。

能玩什么
--------
坦克试驾、教程、单机任务；五国 477 台载具（苏德有地面载具）。
多人、战斗收益都没有。

换载具
------
（）:\WT143\kit\WT143-LocalKit\EDIT-PROFILE.cmd --list tiger
（）:\WT143\kit\WT143-LocalKit\EDIT-PROFILE.cmd --equip <载具ID> --slot 0
改完在游戏里退出离线账号再登一次。

存档
----
每次会话会把真实 Saves 移走、用空目录起步，退出时还回原样。
离线会话的存档快照留在 .state\local-saves\，不会自动带进下一次会话。
强杀进程导致没还原：先关所有 aces.exe，再跑 RECOVER-SAVES.cmd。


注意：这是第三方补丁，只在这个离线副本里用，不要登真实账号。
      磁碟中的现行版本不会被修改。