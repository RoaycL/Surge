# yfamilys 模块目录

来源：[Surge 页面](https://yfamilys.com/surge)。按 URL 去重，模块与面板共 422 个；不包含页面的两份完整配置。

模块保留原作者署名，添加来源标识和分类；外部脚本继续使用原链接。原文快照、SHA-256、脚本依赖及适配说明记录在 `upstreams/yfamilys/manifest.json`。

`Sync yfamilys Surge modules` 每 6 小时读取页面并同步全部模块；单个已有模块返回 HTTP 403/404 时，会提示并保留校验过的旧快照；新模块下载失败、其他下载错误或适配失败仍停止发布。也可在 Actions 手动运行。

代码推送仅重新生成并校验已有快照；定时和手动运行才下载上游，避免反复批量请求。

融合版与同类单 App 模块请择一使用，避免重复的脚本标识和规则覆盖。

语法通过不代表第三方脚本仍可下载，也不代表各 App 功能已实测；账户、订阅、定位等参数须按模块说明自行填写。同一 App 的不同来源模块不要重复启用。

| 名称 | 模块 | 适配说明 |
| --- | --- | --- |
| [🎨面板·美国汽车消费者报告](https://yfamilys.com/sgmodule/car.sgmodule) | [YFamily-Panel-car.sgmodule](../Module/Panel/YFamily-Panel-car.sgmodule) |  |
| [🎨面板·今日辟谣](https://yfamilys.com/sgmodule/rumors.sgmodule) | [YFamily-Panel-rumors.sgmodule](../Module/Panel/YFamily-Panel-rumors.sgmodule) |  |
| [🎨面板·限免APP](https://yfamilys.com/sgmodule/appsdoor.sgmodule) | [YFamily-Panel-appsdoor.sgmodule](../Module/Panel/YFamily-Panel-appsdoor.sgmodule) |  |
| [🎨面板·平台热榜](https://yfamilys.com/sgmodule/hotoday.sgmodule) | [YFamily-Panel-hotoday.sgmodule](../Module/Panel/YFamily-Panel-hotoday.sgmodule) |  |
| [🎨面板·QQ音乐热歌榜](https://yfamilys.com/sgmodule/qm.sgmodule) | [YFamily-Panel-qm.sgmodule](../Module/Panel/YFamily-Panel-qm.sgmodule) |  |
| [🎨面板·网易云热歌榜](https://yfamilys.com/sgmodule/nm.sgmodule) | [YFamily-Panel-nm.sgmodule](../Module/Panel/YFamily-Panel-nm.sgmodule) |  |
| [🎨面板·酷狗音乐热歌榜](https://yfamilys.com/sgmodule/km.sgmodule) | [YFamily-Panel-km.sgmodule](../Module/Panel/YFamily-Panel-km.sgmodule) |  |
| [🎨面板·Billboard](https://yfamilys.com/sgmodule/bb100.sgmodule) | [YFamily-Panel-bb100.sgmodule](../Module/Panel/YFamily-Panel-bb100.sgmodule) |  |
| [🎨面板·新书速递](https://yfamilys.com/sgmodule/book.sgmodule) | [YFamily-Panel-book.sgmodule](../Module/Panel/YFamily-Panel-book.sgmodule) |  |
| [🎨面板·热映电影](https://yfamilys.com/sgmodule/movie.sgmodule) | [YFamily-Panel-movie.sgmodule](../Module/Panel/YFamily-Panel-movie.sgmodule) |  |
| [🎨面板·电视热度榜](https://yfamilys.com/sgmodule/tv.sgmodule) | [YFamily-Panel-tv.sgmodule](../Module/Panel/YFamily-Panel-tv.sgmodule) |  |
| [🎨面板·天气](https://yfamilys.com/sgmodule/tianqi.sgmodule) | [YFamily-Panel-tianqi.sgmodule](../Module/Panel/YFamily-Panel-tianqi.sgmodule) |  |
| [🎨面板·汇率](https://yfamilys.com/sgmodule/rates.sgmodule) | [YFamily-Panel-rates.sgmodule](../Module/Panel/YFamily-Panel-rates.sgmodule) |  |
| [🎨面板·汇率·加密货币](https://yfamilys.com/sgmodule/crypto.sgmodule) | [YFamily-Panel-crypto.sgmodule](../Module/Panel/YFamily-Panel-crypto.sgmodule) |  |
| [🎨面板·油价](https://yfamilys.com/sgmodule/oil.sgmodule) | [YFamily-Panel-oil.sgmodule](../Module/Panel/YFamily-Panel-oil.sgmodule) |  |
| [🎨面板·生活指数](https://yfamilys.com/sgmodule/lifeindex.sgmodule) | [YFamily-Panel-lifeindex.sgmodule](../Module/Panel/YFamily-Panel-lifeindex.sgmodule) |  |
| [🎨面板·历史上的今天](https://yfamilys.com/sgmodule/histoday.sgmodule) | [YFamily-Panel-histoday.sgmodule](../Module/Panel/YFamily-Panel-histoday.sgmodule) |  |
| [🎨面板·节点信息](https://yfamilys.com/sgmodule/ip-api.sgmodule) | [YFamily-Panel-ip-api.sgmodule](../Module/Panel/YFamily-Panel-ip-api.sgmodule) |  |
| [🎨面板·流媒检测](https://yfamilys.com/sgmodule/media.sgmodule) | [YFamily-Panel-media.sgmodule](../Module/Panel/YFamily-Panel-media.sgmodule) |  |
| [🎨面板·GPT检测](https://yfamilys.com/sgmodule/gpt.sgmodule) | [YFamily-Panel-gpt.sgmodule](../Module/Panel/YFamily-Panel-gpt.sgmodule) |  |
| [🎨面板·机场信息](https://yfamilys.com/sgmodule/sub.sgmodule) | [YFamily-Panel-sub.sgmodule](../Module/Panel/YFamily-Panel-sub.sgmodule) |  |
| [Four in One](https://yfamilys.com/module/4in1.module) | [YFamily-4in1.sgmodule](../Module/Enhancement/YFamily-4in1.sgmodule) |  |
| [BingAI for Safari](https://yfamilys.com/module/bfs.module) | [YFamily-bfs.sgmodule](../Module/Enhancement/YFamily-bfs.sgmodule) |  |
| [去广告轻量版](https://yfamilys.com/module/adlite.sgmodule) | [YFamily-adlite.sgmodule](../Module/AdBlock/YFamily-adlite.sgmodule) |  |
| [去广告融合版](https://yfamilys.com/module/startingad.sgmodule) | [YFamily-startingad.sgmodule](../Module/AdBlock/YFamily-startingad.sgmodule) |  |
| [去广告融合版ultra](https://yfamilys.com/module/adultra.sgmodule) | [YFamily-adultra.sgmodule](../Module/AdBlock/YFamily-adultra.sgmodule) |  |
| [去广告融合版ultra+](https://yfamilys.com/module/adultraplus.sgmodule) | [YFamily-adultraplus.sgmodule](../Module/AdBlock/YFamily-adultraplus.sgmodule) |  |
| [去广告融合版ultra max](https://yfamilys.com/module/adultramax.sgmodule) | [YFamily-adultramax.sgmodule](../Module/AdBlock/YFamily-adultramax.sgmodule) |  |
| [accuweather解锁](https://yfamilys.com/module/accu.module) | [YFamily-accu.sgmodule](../Module/Enhancement/YFamily-accu.sgmodule) |  |
| [AdBlock](https://yfamilys.com/module/AdBlock.module) | [YFamily-AdBlock.sgmodule](../Module/AdBlock/YFamily-AdBlock.sgmodule) |  |
| [alarmy](https://yfamilys.com/module/alarmy.module) | [YFamily-alarmy.sgmodule](../Module/Enhancement/YFamily-alarmy.sgmodule) |  |
| [aloha](https://yfamilys.com/module/aloha.module) | [YFamily-aloha.sgmodule](../Module/Enhancement/YFamily-aloha.sgmodule) |  |
| [爱美剧](https://yfamilys.com/sgmodule/amj.module) | [YFamily-amj.sgmodule](../Module/AdBlock/YFamily-amj.sgmodule) |  |
| [Background Eraser](https://yfamilys.com/module/aosoft.module) | [YFamily-aosoft.sgmodule](../Module/Enhancement/YFamily-aosoft.sgmodule) |  |
| [appraven](https://yfamilys.com/module/appraven.module) | [YFamily-appraven.sgmodule](../Module/Enhancement/YFamily-appraven.sgmodule) |  |
| [audiomack](https://yfamilys.com/module/audiomack.module) | [YFamily-audiomack.sgmodule](../Module/Enhancement/YFamily-audiomack.sgmodule) |  |
| [b612相机](https://yfamilys.com/module/b612.module) | [YFamily-b612.sgmodule](../Module/Enhancement/YFamily-b612.sgmodule) |  |
| [百度云倍速](https://yfamilys.com/module/baiducloud.sgmodule) | [YFamily-baiducloud.sgmodule](../Module/Enhancement/YFamily-baiducloud.sgmodule) |  |
| [白描](https://yfamilys.com/module/baimiao.module) | [YFamily-baimiao.sgmodule](../Module/Enhancement/YFamily-baimiao.sgmodule) |  |
| [bazaart](https://yfamilys.com/module/bazaart.module) | [YFamily-bazaart.sgmodule](../Module/Enhancement/YFamily-bazaart.sgmodule) |  |
| [布丁锁屏](https://yfamilys.com/module/bdsp.module) | [YFamily-bdsp.sgmodule](../Module/Enhancement/YFamily-bdsp.sgmodule) |  |
| [bedtime fan](https://yfamilys.com/module/bedtime-fan.module) | [YFamily-bedtime-fan.sgmodule](../Module/Enhancement/YFamily-bedtime-fan.sgmodule) |  |
| [bilibili HD](https://yfamilys.com/module/bili.module) | [YFamily-bili.sgmodule](../Module/Enhancement/YFamily-bili.sgmodule) |  |
| [bilibili NoAD](https://yfamilys.com/sgmodule/biliad.module) | [YFamily-biliad.sgmodule](../Module/AdBlock/YFamily-biliad.sgmodule) | 修复丢失分隔符的重定向规则。 |
| [波点音乐](https://yfamilys.com/module/Bodian.module) | [YFamily-Bodian.sgmodule](../Module/AdBlock/YFamily-Bodian.sgmodule) |  |
| [BOOM](https://yfamilys.com/module/boom.module) | [YFamily-boom.sgmodule](../Module/Enhancement/YFamily-boom.sgmodule) |  |
| [boxjs](https://yfamilys.com/module/boxjs.sgmodule) | [YFamily-boxjs.sgmodule](../Module/Enhancement/YFamily-boxjs.sgmodule) |  |
| [财新文章解锁](https://yfamilys.com/module/caixin.module) | [YFamily-caixin.sgmodule](../Module/Enhancement/YFamily-caixin.sgmodule) |  |
| [彩云天气](https://yfamilys.com/module/caiyun.module) | [YFamily-caiyun.sgmodule](../Module/Enhancement/YFamily-caiyun.sgmodule) |  |
| [计算器HD](https://yfamilys.com/module/calculator.module) | [YFamily-calculator.sgmodule](../Module/Enhancement/YFamily-calculator.sgmodule) |  |
| [扫描全能王](https://yfamilys.com/module/camscanner.sgmodule) | [YFamily-camscanner.sgmodule](../Module/Enhancement/YFamily-camscanner.sgmodule) |  |
| [克拉壁纸](https://yfamilys.com/module/clarity.module) | [YFamily-clarity.sgmodule](../Module/Enhancement/YFamily-clarity.sgmodule) |  |
| [colorwidgets](https://yfamilys.com/module/colorwidgets.module) | [YFamily-colorwidgets.sgmodule](../Module/Enhancement/YFamily-colorwidgets.sgmodule) |  |
| [dailyyoga](https://yfamilys.com/module/dailyyoga.module) | [YFamily-dailyyoga.sgmodule](../Module/Enhancement/YFamily-dailyyoga.sgmodule) |  |
| [大蓝鲸](https://yfamilys.com/module/dalanjing.module) | [YFamily-dalanjing.sgmodule](../Module/Enhancement/YFamily-dalanjing.sgmodule) |  |
| [darkroom](https://yfamilys.com/module/darkroom.module) | [YFamily-darkroom.sgmodule](../Module/Enhancement/YFamily-darkroom.sgmodule) |  |
| [读书笔记](https://yfamilys.com/module/dsbj.module) | [YFamily-dsbj.sgmodule](../Module/Enhancement/YFamily-dsbj.sgmodule) |  |
| [第一弹](https://yfamilys.com/module/dyd.module) | [YFamily-dyd.sgmodule](../Module/AdBlock/YFamily-dyd.sgmodule) |  |
| [儿哥点点](https://yfamilys.com/module/egdd.module) | [YFamily-egdd.sgmodule](../Module/Enhancement/YFamily-egdd.sgmodule) |  |
| [ellabook](https://yfamilys.com/module/ellabook.module) | [YFamily-ellabook.sgmodule](../Module/Enhancement/YFamily-ellabook.sgmodule) |  |
| [emby](https://yfamilys.com/module/emby.sgmodule) | [YFamily-emby.sgmodule](../Module/Enhancement/YFamily-emby.sgmodule) |  |
| [emmo](https://yfamilys.com/module/emmo.module) | [YFamily-emmo.sgmodule](../Module/Enhancement/YFamily-emmo.sgmodule) |  |
| [fabulous](https://yfamilys.com/module/fabulous.module) | [YFamily-fabulous.sgmodule](../Module/Enhancement/YFamily-fabulous.sgmodule) |  |
| [番茄小说](https://yfamilys.com/module/fanqie.module) | [FanQieNovel.sgmodule](../Module/AdBlock/FanQieNovel.sgmodule) | 沿用已有番茄模块地址；切换原生 Surge 上游。 |
| [fantastical](https://yfamilys.com/module/fantastical.module) | [YFamily-fantastical.sgmodule](../Module/Enhancement/YFamily-fantastical.sgmodule) |  |
| [fimo](https://yfamilys.com/module/fimo.module) | [YFamily-fimo.sgmodule](../Module/Enhancement/YFamily-fimo.sgmodule) |  |
| [grammarly](https://yfamilys.com/module/grammarly.module) | [YFamily-grammarly.sgmodule](../Module/Enhancement/YFamily-grammarly.sgmodule) |  |
| [grow](https://yfamilys.com/module/grow.module) | [YFamily-grow.sgmodule](../Module/Enhancement/YFamily-grow.sgmodule) |  |
| [烘焙小屋](https://yfamilys.com/module/hbxw.module) | [YFamily-hbxw.sgmodule](../Module/Enhancement/YFamily-hbxw.sgmodule) |  |
| [京东历史价格](https://yfamilys.com/module/HistoryPrice.sgmodule) | [YFamily-HistoryPrice.sgmodule](../Module/Enhancement/YFamily-HistoryPrice.sgmodule) |  |
| [海豚记账本](https://yfamilys.com/module/htjzb.module) | [YFamily-htjzb.sgmodule](../Module/Enhancement/YFamily-htjzb.sgmodule) |  |
| [hyperweb](https://yfamilys.com/module/hyperweb.module) | [YFamily-hyperweb.sgmodule](../Module/Enhancement/YFamily-hyperweb.sgmodule) |  |
| [ilovepdf](https://yfamilys.com/module/ilovepdf.module) | [YFamily-ilovepdf.sgmodule](../Module/Enhancement/YFamily-ilovepdf.sgmodule) |  |
| [imuseum](https://yfamilys.com/module/imuseum.module) | [YFamily-imuseum.sgmodule](../Module/Enhancement/YFamily-imuseum.sgmodule) |  |
| [invideo](https://yfamilys.com/module/invideo.module) | [YFamily-invideo.sgmodule](../Module/Enhancement/YFamily-invideo.sgmodule) |  |
| [jibjab](https://yfamilys.com/module/jibjab.module) | [YFamily-jibjab.sgmodule](../Module/Enhancement/YFamily-jibjab.sgmodule) |  |
| [句读](https://yfamilys.com/module/judou.module) | [YFamily-judou.sgmodule](../Module/Enhancement/YFamily-judou.sgmodule) |  |
| [kika](https://yfamilys.com/module/kika.module) | [YFamily-kika.sgmodule](../Module/Enhancement/YFamily-kika.sgmodule) |  |
| [酷我音乐](https://yfamilys.com/module/kuwo-unlock.sgmodule) | [YFamily-kuwo-unlock.sgmodule](../Module/Enhancement/YFamily-kuwo-unlock.sgmodule) |  |
| [lightroom](https://yfamilys.com/module/lightroom.module) | [YFamily-lightroom.sgmodule](../Module/Enhancement/YFamily-lightroom.sgmodule) |  |
| [流利说·阅读](https://yfamilys.com/module/lls.module) | [YFamily-lls.sgmodule](../Module/Enhancement/YFamily-lls.sgmodule) |  |
| [免耽漫画](https://yfamilys.com/module/mdmanhua.module) | [YFamily-mdmanhua.sgmodule](../Module/Enhancement/YFamily-mdmanhua.sgmodule) |  |
| [美篇](https://yfamilys.com/module/meipian.module) | [YFamily-meipian.sgmodule](../Module/Enhancement/YFamily-meipian.sgmodule) |  |
| [meistertask](https://yfamilys.com/module/meistertask.module) | [YFamily-meistertask.sgmodule](../Module/Enhancement/YFamily-meistertask.sgmodule) |  |
| [美图秀秀](https://yfamilys.com/module/meituxx.module) | [YFamily-meituxx.sgmodule](../Module/Enhancement/YFamily-meituxx.sgmodule) |  |
| [漫画台](https://yfamilys.com/module/mht.module) | [YFamily-mht.sgmodule](../Module/Enhancement/YFamily-mht.sgmodule) |  |
| [mix-camera](https://yfamilys.com/module/mix-camera.module) | [YFamily-mix-camera.sgmodule](../Module/Enhancement/YFamily-mix-camera.sgmodule) |  |
| [马卡龙玩图](https://yfamilys.com/module/mklwt.module) | [YFamily-mklwt.sgmodule](../Module/Enhancement/YFamily-mklwt.sgmodule) |  |
| [mojo](https://yfamilys.com/module/mojo.module) | [YFamily-mojo.sgmodule](../Module/Enhancement/YFamily-mojo.sgmodule) |  |
| [molycam](https://yfamilys.com/module/molycam.module) | [YFamily-molycam.sgmodule](../Module/Enhancement/YFamily-molycam.sgmodule) |  |
| [musixmatch](https://yfamilys.com/module/musixmatch.module) | [YFamily-musixmatch.sgmodule](../Module/Enhancement/YFamily-musixmatch.sgmodule) |  |
| [myfitnesspal](https://yfamilys.com/module/myfitnesspal.module) | [YFamily-myfitnesspal.sgmodule](../Module/Enhancement/YFamily-myfitnesspal.sgmodule) |  |
| [myplate](https://yfamilys.com/module/myplate.module) | [YFamily-myplate.sgmodule](../Module/Enhancement/YFamily-myplate.sgmodule) |  |
| [奈飞评分+双字幕](https://yfamilys.com/module/netflix_rating.sgmodule) | [YFamily-netflix_rating.sgmodule](../Module/Enhancement/YFamily-netflix_rating.sgmodule) |  |
| [nicegram](https://yfamilys.com/module/nicegram.module) | [YFamily-nicegram.sgmodule](../Module/Enhancement/YFamily-nicegram.sgmodule) |  |
| [notability](https://yfamilys.com/module/notability.module) | [YFamily-notability.sgmodule](../Module/Enhancement/YFamily-notability.sgmodule) |  |
| [Now冥想](https://yfamilys.com/module/now.module) | [YFamily-now.sgmodule](../Module/Enhancement/YFamily-now.sgmodule) |  |
| [奶由壁纸](https://yfamilys.com/module/nybz.module) | [YFamily-nybz.sgmodule](../Module/Enhancement/YFamily-nybz.sgmodule) |  |
| [oldroll](https://yfamilys.com/module/oldroll.module) | [YFamily-oldroll.sgmodule](../Module/Enhancement/YFamily-oldroll.sgmodule) |  |
| [peak](https://yfamilys.com/module/peak.module) | [YFamily-peak.sgmodule](../Module/Enhancement/YFamily-peak.sgmodule) |  |
| [配音秀](https://yfamilys.com/module/peiyinxiu.module) | [YFamily-peiyinxiu.sgmodule](../Module/Enhancement/YFamily-peiyinxiu.sgmodule) |  |
| [photomath](https://yfamilys.com/module/photomath.module) | [YFamily-photomath.sgmodule](../Module/Enhancement/YFamily-photomath.sgmodule) |  |
| [photoshop Express](https://yfamilys.com/module/photoshop.module) | [YFamily-photoshop.sgmodule](../Module/Enhancement/YFamily-photoshop.sgmodule) |  |
| [piccollage](https://yfamilys.com/module/piccollage.module) | [YFamily-piccollage.sgmodule](../Module/Enhancement/YFamily-piccollage.sgmodule) |  |
| [picsart](https://yfamilys.com/module/picsart.module) | [YFamily-picsart.sgmodule](../Module/Enhancement/YFamily-picsart.sgmodule) |  |
| [pillow](https://yfamilys.com/module/pillow.module) | [YFamily-pillow.sgmodule](../Module/Enhancement/YFamily-pillow.sgmodule) |  |
| [pixelcut](https://yfamilys.com/module/pixelcut.module) | [YFamily-pixelcut.sgmodule](../Module/Enhancement/YFamily-pixelcut.sgmodule) |  |
| [pocket lists](https://yfamilys.com/module/pocketlists.module) | [YFamily-pocketlists.sgmodule](../Module/Enhancement/YFamily-pocketlists.sgmodule) |  |
| [polarr](https://yfamilys.com/module/polarr.module) | [YFamily-polarr.sgmodule](../Module/Enhancement/YFamily-polarr.sgmodule) |  |
| [皮皮虾](https://yfamilys.com/module/ppx.module) | [YFamily-ppx.sgmodule](../Module/AdBlock/YFamily-ppx.sgmodule) |  |
| [起伏](https://yfamilys.com/module/qifu.module) | [YFamily-qifu.sgmodule](../Module/Enhancement/YFamily-qifu.sgmodule) |  |
| [七猫小说](https://yfamilys.com/module/qmxs.module) | [YFamily-qmxs.sgmodule](../Module/Enhancement/YFamily-qmxs.sgmodule) |  |
| [多重搜索](https://yfamilys.com/module/multisearch.module) | [YFamily-multisearch.sgmodule](../Module/Enhancement/YFamily-multisearch.sgmodule) |  |
| [人人视频](https://yfamilys.com/module/rrsp.module) | [YFamily-rrsp.sgmodule](../Module/AdBlock/YFamily-rrsp.sgmodule) |  |
| [时光手账](https://yfamilys.com/module/sgsz.module) | [YFamily-sgsz.sgmodule](../Module/Enhancement/YFamily-sgsz.sgmodule) |  |
| [shadowlinkVPN](https://yfamilys.com/module/shadowlinkVPN.module) | [YFamily-shadowlinkVPN.sgmodule](../Module/Enhancement/YFamily-shadowlinkVPN.sgmodule) |  |
| [smallpdf](https://yfamilys.com/module/smallpdf.module) | [YFamily-smallpdf.sgmodule](../Module/Enhancement/YFamily-smallpdf.sgmodule) |  |
| [石墨文档](https://yfamilys.com/module/smwd.module) | [YFamily-smwd.sgmodule](../Module/Enhancement/YFamily-smwd.sgmodule) |  |
| [少年得到](https://yfamilys.com/module/sndd.module) | [YFamily-sndd.sgmodule](../Module/Enhancement/YFamily-sndd.sgmodule) |  |
| [soundcloud](https://yfamilys.com/module/soundcloud.module) | [YFamily-soundcloud.sgmodule](../Module/Enhancement/YFamily-soundcloud.sgmodule) |  |
| [spotify](https://yfamilys.com/sgmodule/spotifyVIP.sgmodule) | [YFamily-spotifyVIP.sgmodule](../Module/Enhancement/YFamily-spotifyVIP.sgmodule) | 将 Spotify 远程配置开关转为 Surge 注释前缀参数；默认关闭远程处理，保留本地回退和原脚本地址。 |
| [substore](https://yfamilys.com/module/substore.sgmodule) | [YFamily-substore.sgmodule](../Module/Enhancement/YFamily-substore.sgmodule) |  |
| [symbolab](https://yfamilys.com/module/symbolab.module) | [YFamily-symbolab.sgmodule](../Module/Enhancement/YFamily-symbolab.sgmodule) |  |
| [tangerine](https://yfamilys.com/module/tangerine.module) | [YFamily-tangerine.sgmodule](../Module/Enhancement/YFamily-tangerine.sgmodule) |  |
| [tenpercent](https://yfamilys.com/module/tenpercent.module) | [YFamily-tenpercent.sgmodule](../Module/Enhancement/YFamily-tenpercent.sgmodule) |  |
| [迅雷](https://yfamilys.com/module/thunder.module) | [YFamily-thunder.sgmodule](../Module/Enhancement/YFamily-thunder.sgmodule) |  |
| [tok cam](https://yfamilys.com/module/tokcam.module) | [YFamily-tokcam.sgmodule](../Module/Enhancement/YFamily-tokcam.sgmodule) |  |
| [图图记账](https://yfamilys.com/module/tutu.module) | [YFamily-tutu.sgmodule](../Module/Enhancement/YFamily-tutu.sgmodule) |  |
| [vista看天下](https://yfamilys.com/module/vista.module) | [YFamily-vista.sgmodule](../Module/Enhancement/YFamily-vista.sgmodule) |  |
| [vsco](https://yfamilys.com/module/vsco.module) | [YFamily-vsco.sgmodule](../Module/Enhancement/YFamily-vsco.sgmodule) |  |
| [wallcraft](https://yfamilys.com/module/wallcraft.module) | [YFamily-wallcraft.sgmodule](../Module/Enhancement/YFamily-wallcraft.sgmodule) |  |
| [豌豆清单](https://yfamilys.com/module/wdqd.module) | [YFamily-wdqd.sgmodule](../Module/Enhancement/YFamily-wdqd.sgmodule) |  |
| [微信公众号去广告](https://yfamilys.com/module/wechatad.module) | [YFamily-wechatad.sgmodule](../Module/AdBlock/YFamily-wechatad.sgmodule) |  |
| [微博去广告](https://yfamilys.com/module/weiboad.module) | [YFamily-weiboad.sgmodule](../Module/AdBlock/YFamily-weiboad.sgmodule) |  |
| [workout for women](https://yfamilys.com/module/wfw.module) | [YFamily-wfw.sgmodule](../Module/Enhancement/YFamily-wfw.sgmodule) |  |
| [widgetsmith](https://yfamilys.com/module/widgetsmith.module) | [YFamily-widgetsmith.sgmodule](../Module/Enhancement/YFamily-widgetsmith.sgmodule) |  |
| [万能变声器](https://yfamilys.com/module/wnbsq.module) | [YFamily-wnbsq.sgmodule](../Module/Enhancement/YFamily-wnbsq.sgmodule) |  |
| [网易蜗牛读书](https://yfamilys.com/module/wnds.module) | [YFamily-wnds.sgmodule](../Module/Enhancement/YFamily-wnds.sgmodule) |  |
| [WPS](https://yfamilys.com/module/WPS.module) | [YFamily-WPS.sgmodule](../Module/Enhancement/YFamily-WPS.sgmodule) |  |
| [西窗烛](https://yfamilys.com/module/xcz.module) | [YFamily-xcz.sgmodule](../Module/Enhancement/YFamily-xcz.sgmodule) |  |
| [小影](https://yfamilys.com/module/xiaoying.module) | [YFamily-xiaoying.sgmodule](../Module/Enhancement/YFamily-xiaoying.sgmodule) |  |
| [香蕉视频](https://yfamilys.com/module/xjsp.module) | [YFamily-xjsp.sgmodule](../Module/Enhancement/YFamily-xjsp.sgmodule) |  |
| [xmind思维导图](https://yfamilys.com/module/xmind.module) | [YFamily-xmind.sgmodule](../Module/Enhancement/YFamily-xmind.sgmodule) |  |
| [喜马拉雅去广告](https://yfamilys.com/module/xmlyad.module) | [YFamily-xmlyad.sgmodule](../Module/AdBlock/YFamily-xmlyad.sgmodule) |  |
| [小习惯](https://yfamilys.com/module/xxg.module) | [YFamily-xxg.sgmodule](../Module/Enhancement/YFamily-xxg.sgmodule) |  |
| [新语听书](https://yfamilys.com/module/xyts.module) | [YFamily-xyts.sgmodule](../Module/Enhancement/YFamily-xyts.sgmodule) |  |
| [有道云笔记](https://yfamilys.com/module/ydybj.module) | [YFamily-ydybj.sgmodule](../Module/Enhancement/YFamily-ydybj.sgmodule) |  |
| [亦飞GIF](https://yfamilys.com/module/yifeigif.module) | [YFamily-yifeigif.sgmodule](../Module/Enhancement/YFamily-yifeigif.sgmodule) |  |
| [一甜相机](https://yfamilys.com/module/yitian.module) | [YFamily-yitian.sgmodule](../Module/Enhancement/YFamily-yitian.sgmodule) |  |
| [一言](https://yfamilys.com/module/yiyan.module) | [YFamily-yiyan.sgmodule](../Module/Enhancement/YFamily-yiyan.sgmodule) |  |
| [云听](https://yfamilys.com/module/yunting.module) | [YFamily-yunting.sgmodule](../Module/Enhancement/YFamily-yunting.sgmodule) |  |
| [语文趣配音](https://yfamilys.com/module/ywqpy.module) | [YFamily-ywqpy.sgmodule](../Module/Enhancement/YFamily-ywqpy.sgmodule) |  |
| [斑马海报](https://yfamilys.com/module/zebra.module) | [YFamily-zebra.sgmodule](../Module/Enhancement/YFamily-zebra.sgmodule) |  |
| [知乎去广告](https://yfamilys.com/sgmodule/ZhihuBlock.sgmodule) | [YFamily-ZhihuBlock.sgmodule](../Module/AdBlock/YFamily-ZhihuBlock.sgmodule) |  |
| [知乎优化](https://yfamilys.com/module/ZhihuOpt.sgmodule) | [YFamily-ZhihuOpt.sgmodule](../Module/Enhancement/YFamily-ZhihuOpt.sgmodule) |  |
| [纸条](https://yfamilys.com/module/zhitiao.module) | [YFamily-zhitiao.sgmodule](../Module/Enhancement/YFamily-zhitiao.sgmodule) |  |
| [指尖时光](https://yfamilys.com/module/zjsg.module) | [YFamily-zjsg.sgmodule](../Module/Enhancement/YFamily-zjsg.sgmodule) |  |
| [知音漫客](https://yfamilys.com/module/zymk.module) | [YFamily-zymk.sgmodule](../Module/Enhancement/YFamily-zymk.sgmodule) |  |
| [Spotify歌词翻译](https://yfamilys.com/module/spotify_lyric.module) | [YFamily-spotify_lyric.sgmodule](../Module/Enhancement/YFamily-spotify_lyric.sgmodule) | 将 C 风格说明注释改为 Surge 行注释。 |
| [NFC门禁卡公交卡](https://yfamilys.com/module/nfc.module) | [YFamily-nfc.sgmodule](../Module/Enhancement/YFamily-nfc.sgmodule) |  |
| [搜图神器](https://yfamilys.com/module/stsq.module) | [YFamily-stsq.sgmodule](../Module/Enhancement/YFamily-stsq.sgmodule) |  |
| [彩云天气通知任务](https://yfamilys.com/module/caiyun_cron.module) | [YFamily-caiyun_cron.sgmodule](../Module/Enhancement/YFamily-caiyun_cron.sgmodule) | 将 C 风格说明注释改为 Surge 行注释。 |
| [Calm解锁](https://yfamilys.com/module/calm.module) | [YFamily-calm.sgmodule](../Module/Enhancement/YFamily-calm.sgmodule) |  |
| [HTTPS抓包](https://yfamilys.com/module/https.module) | [YFamily-https.sgmodule](../Module/Enhancement/YFamily-https.sgmodule) |  |
| [SSA丝社](https://yfamilys.com/module/ssa.module) | [YFamily-ssa.sgmodule](../Module/Enhancement/YFamily-ssa.sgmodule) |  |
| [小小优趣](https://yfamilys.com/module/xxyq.module) | [YFamily-xxyq.sgmodule](../Module/Enhancement/YFamily-xxyq.sgmodule) |  |
| [幻影相册](https://yfamilys.com/module/hyxc.module) | [YFamily-hyxc.sgmodule](../Module/Enhancement/YFamily-hyxc.sgmodule) |  |
| [精塾国学](https://yfamilys.com/module/jsgx.module) | [YFamily-jsgx.sgmodule](../Module/Enhancement/YFamily-jsgx.sgmodule) |  |
| [PrettyUp](https://yfamilys.com/module/prettyup.module) | [YFamily-prettyup.sgmodule](../Module/Enhancement/YFamily-prettyup.sgmodule) |  |
| [微博lite去广告](https://yfamilys.com/sgmodule/weibolitead.module) | [YFamily-weibolitead.sgmodule](../Module/AdBlock/YFamily-weibolitead.sgmodule) |  |
| [BILI自动地区](https://yfamilys.com/module/bili-region.module) | [YFamily-bili-region.sgmodule](../Module/Enhancement/YFamily-bili-region.sgmodule) |  |
| [CUBOX](https://yfamilys.com/module/cubox.sgmodule) | [YFamily-cubox.sgmodule](../Module/Enhancement/YFamily-cubox.sgmodule) |  |
| [pandora](https://yfamilys.com/module/pandora.module) | [YFamily-pandora.sgmodule](../Module/Enhancement/YFamily-pandora.sgmodule) |  |
| [微信阅读积分兑换](https://yfamilys.com/module/wechatread.module) | [YFamily-wechatread.sgmodule](../Module/Enhancement/YFamily-wechatread.sgmodule) |  |
| [来音智能陪练](https://yfamilys.com/module/ly.module) | [YFamily-ly.sgmodule](../Module/Enhancement/YFamily-ly.sgmodule) |  |
| [熊掌记](https://yfamilys.com/module/xzj.module) | [YFamily-xzj.sgmodule](../Module/Enhancement/YFamily-xzj.sgmodule) |  |
| [如期](https://yfamilys.com/module/rq.module) | [YFamily-rq.sgmodule](../Module/Enhancement/YFamily-rq.sgmodule) |  |
| [CEO周课](https://yfamilys.com/module/ceo.module) | [YFamily-ceo.sgmodule](../Module/Enhancement/YFamily-ceo.sgmodule) |  |
| [Fileball](https://yfamilys.com/module/fileball.module) | [YFamily-fileball.sgmodule](../Module/Enhancement/YFamily-fileball.sgmodule) |  |
| [1blocker](https://yfamilys.com/module/1blocker.module) | [YFamily-1blocker.sgmodule](../Module/Enhancement/YFamily-1blocker.sgmodule) |  |
| [AI换脸秀](https://yfamilys.com/module/ai.module) | [YFamily-ai.sgmodule](../Module/Enhancement/YFamily-ai.sgmodule) |  |
| [proknockout](https://yfamilys.com/module/proknockout.module) | [YFamily-proknockout.sgmodule](../Module/Enhancement/YFamily-proknockout.sgmodule) |  |
| [青柠海报](https://yfamilys.com/module/qnhb.module) | [YFamily-qnhb.sgmodule](../Module/Enhancement/YFamily-qnhb.sgmodule) |  |
| [Faintv](https://yfamilys.com/module/faintv.module) | [YFamily-faintv.sgmodule](../Module/AdBlock/YFamily-faintv.sgmodule) |  |
| [微信听书](https://yfamilys.com/module/wxts.module) | [YFamily-wxts.sgmodule](../Module/Enhancement/YFamily-wxts.sgmodule) |  |
| [人民日报去广告](https://yfamilys.com/module/rmrb.module) | [YFamily-rmrb.sgmodule](../Module/AdBlock/YFamily-rmrb.sgmodule) |  |
| [爱企查](https://yfamilys.com/module/aqc.module) | [YFamily-aqc.sgmodule](../Module/Enhancement/YFamily-aqc.sgmodule) |  |
| [微信读书免费卡解锁](https://yfamilys.com/module/wxds.module) | [YFamily-wxds.sgmodule](../Module/Enhancement/YFamily-wxds.sgmodule) |  |
| [chic](https://yfamilys.com/module/chic.module) | [YFamily-chic.sgmodule](../Module/Enhancement/YFamily-chic.sgmodule) |  |
| [有道词典](https://yfamilys.com/module/ydcd.module) | [YFamily-ydcd.sgmodule](../Module/Enhancement/YFamily-ydcd.sgmodule) |  |
| [网速测试大师](https://yfamilys.com/module/wscsds.module) | [YFamily-wscsds.sgmodule](../Module/Enhancement/YFamily-wscsds.sgmodule) |  |
| [网速管家](https://yfamilys.com/module/wsgj.module) | [YFamily-wsgj.sgmodule](../Module/Enhancement/YFamily-wsgj.sgmodule) |  |
| [EFEKT美易](https://yfamilys.com/module/efekt.module) | [YFamily-efekt.sgmodule](../Module/Enhancement/YFamily-efekt.sgmodule) |  |
| [WPS稻壳会员](https://yfamilys.com/module/doc.module) | [YFamily-doc.sgmodule](../Module/Enhancement/YFamily-doc.sgmodule) |  |
| [米克锁屏](https://yfamilys.com/module/mksp.module) | [YFamily-mksp.sgmodule](../Module/Enhancement/YFamily-mksp.sgmodule) |  |
| [阿布睡前故事](https://yfamilys.com/module/absqgs.module) | [YFamily-absqgs.sgmodule](../Module/Enhancement/YFamily-absqgs.sgmodule) |  |
| [collart](https://yfamilys.com/module/collart.module) | [YFamily-collart.sgmodule](../Module/Enhancement/YFamily-collart.sgmodule) |  |
| [博商小麦](https://yfamilys.com/module/bsxm.module) | [YFamily-bsxm.sgmodule](../Module/Enhancement/YFamily-bsxm.sgmodule) |  |
| [MEMRISE](https://yfamilys.com/module/memrise.module) | [YFamily-memrise.sgmodule](../Module/Enhancement/YFamily-memrise.sgmodule) |  |
| [堆糖](https://yfamilys.com/module/duitang.module) | [YFamily-duitang.sgmodule](../Module/Enhancement/YFamily-duitang.sgmodule) |  |
| [Flomo](https://yfamilys.com/module/flomo.module) | [YFamily-flomo.sgmodule](../Module/Enhancement/YFamily-flomo.sgmodule) |  |
| [APTV](https://yfamilys.com/module/aptv.module) | [YFamily-aptv.sgmodule](../Module/Enhancement/YFamily-aptv.sgmodule) |  |
| [香哈菜谱大全](https://yfamilys.com/module/cp.module) | [YFamily-cp.sgmodule](../Module/Enhancement/YFamily-cp.sgmodule) |  |
| [长相思](https://yfamilys.com/module/cxs.module) | [YFamily-cxs.sgmodule](../Module/Enhancement/YFamily-cxs.sgmodule) |  |
| [电子请柬制作](https://yfamilys.com/module/dzqj.module) | [YFamily-dzqj.sgmodule](../Module/Enhancement/YFamily-dzqj.sgmodule) |  |
| [黄油相机](https://yfamilys.com/module/hyxj.module) | [YFamily-hyxj.sgmodule](../Module/Enhancement/YFamily-hyxj.sgmodule) |  |
| [Lingokids](https://yfamilys.com/module/lingokids.module) | [YFamily-lingokids.sgmodule](../Module/Enhancement/YFamily-lingokids.sgmodule) |  |
| [百度文库](https://yfamilys.com/module/bdwk.module) | [YFamily-bdwk.sgmodule](../Module/Enhancement/YFamily-bdwk.sgmodule) |  |
| [Craft](https://yfamilys.com/module/craft.module) | [YFamily-craft.sgmodule](../Module/Enhancement/YFamily-craft.sgmodule) |  |
| [Panda小组件](https://yfamilys.com/module/panda.module) | [YFamily-panda.sgmodule](../Module/Enhancement/YFamily-panda.sgmodule) |  |
| [Keep](https://yfamilys.com/module/keep.module) | [YFamily-keep.sgmodule](../Module/Enhancement/YFamily-keep.sgmodule) |  |
| [Documents](https://yfamilys.com/module/documents.module) | [YFamily-documents.sgmodule](../Module/Enhancement/YFamily-documents.sgmodule) |  |
| [Planny](https://yfamilys.com/module/planny.module) | [YFamily-planny.sgmodule](../Module/Enhancement/YFamily-planny.sgmodule) |  |
| [Ego Reader](https://yfamilys.com/module/ego.module) | [YFamily-ego.sgmodule](../Module/Enhancement/YFamily-ego.sgmodule) |  |
| [极速扫描仪](https://yfamilys.com/module/jssmy.module) | [YFamily-jssmy.sgmodule](../Module/Enhancement/YFamily-jssmy.sgmodule) |  |
| [指尖笔记](https://yfamilys.com/module/zjbj.module) | [YFamily-zjbj.sgmodule](../Module/Enhancement/YFamily-zjbj.sgmodule) |  |
| [钱迹](https://yfamilys.com/module/qj.module) | [YFamily-qj.sgmodule](../Module/Enhancement/YFamily-qj.sgmodule) |  |
| [Agenda](https://yfamilys.com/module/agenda.module) | [YFamily-agenda.sgmodule](../Module/Enhancement/YFamily-agenda.sgmodule) |  |
| [Day One](https://yfamilys.com/module/dayone.module) | [YFamily-dayone.sgmodule](../Module/Enhancement/YFamily-dayone.sgmodule) |  |
| [Usage](https://yfamilys.com/module/usage.module) | [YFamily-usage.sgmodule](../Module/Enhancement/YFamily-usage.sgmodule) |  |
| [谜底时钟](https://yfamilys.com/module/mdsz.module) | [YFamily-mdsz.sgmodule](../Module/Enhancement/YFamily-mdsz.sgmodule) |  |
| [MoneyThings](https://yfamilys.com/module/moneythings.module) | [YFamily-moneythings.sgmodule](../Module/Enhancement/YFamily-moneythings.sgmodule) |  |
| [手机扫描仪](https://yfamilys.com/module/sjsmy.module) | [YFamily-sjsmy.sgmodule](../Module/Enhancement/YFamily-sjsmy.sgmodule) |  |
| [Sorted](https://yfamilys.com/module/sorted.module) | [YFamily-sorted.sgmodule](../Module/Enhancement/YFamily-sorted.sgmodule) |  |
| [尽简衣橱](https://yfamilys.com/module/jjyc.module) | [YFamily-jjyc.sgmodule](../Module/Enhancement/YFamily-jjyc.sgmodule) |  |
| [看理想](https://yfamilys.com/module/klx.module) | [YFamily-klx.sgmodule](../Module/Enhancement/YFamily-klx.sgmodule) |  |
| [目标地图](https://yfamilys.com/module/mbdt.module) | [YFamily-mbdt.sgmodule](../Module/Enhancement/YFamily-mbdt.sgmodule) |  |
| [拼图酱](https://yfamilys.com/module/ptj.module) | [YFamily-ptj.sgmodule](../Module/Enhancement/YFamily-ptj.sgmodule) |  |
| [向日葵阅读](https://yfamilys.com/module/xrk.module) | [YFamily-xrk.sgmodule](../Module/Enhancement/YFamily-xrk.sgmodule) |  |
| [卡片日记](https://yfamilys.com/module/kprj.module) | [YFamily-kprj.sgmodule](../Module/Enhancement/YFamily-kprj.sgmodule) |  |
| [莉景天气](https://yfamilys.com/module/ljtq.module) | [YFamily-ljtq.sgmodule](../Module/Enhancement/YFamily-ljtq.sgmodule) |  |
| [Motivation](https://yfamilys.com/module/motivation.module) | [YFamily-motivation.sgmodule](../Module/Enhancement/YFamily-motivation.sgmodule) |  |
| [PDF Viewer](https://yfamilys.com/module/pdfviewer.module) | [YFamily-pdfviewer.sgmodule](../Module/Enhancement/YFamily-pdfviewer.sgmodule) |  |
| [Percento](https://yfamilys.com/module/percento.module) | [YFamily-percento.sgmodule](../Module/Enhancement/YFamily-percento.sgmodule) |  |
| [Pixelance](https://yfamilys.com/module/pixelance.module) | [YFamily-pixelance.sgmodule](../Module/Enhancement/YFamily-pixelance.sgmodule) |  |
| [Retake](https://yfamilys.com/module/retake.module) | [YFamily-retake.sgmodule](../Module/Enhancement/YFamily-retake.sgmodule) |  |
| [色采](https://yfamilys.com/module/sc.module) | [YFamily-sc.sgmodule](../Module/Enhancement/YFamily-sc.sgmodule) |  |
| [闪萌表情](https://yfamilys.com/module/smbq.module) | [YFamily-smbq.sgmodule](../Module/Enhancement/YFamily-smbq.sgmodule) |  |
| [音频剪辑](https://yfamilys.com/module/ypjj.module) | [YFamily-ypjj.sgmodule](../Module/Enhancement/YFamily-ypjj.sgmodule) |  |
| [Varlens](https://yfamilys.com/module/varlens.module) | [YFamily-varlens.sgmodule](../Module/Enhancement/YFamily-varlens.sgmodule) |  |
| [一木记账](https://yfamilys.com/module/ymjz.module) | [YFamily-ymjz.sgmodule](../Module/Enhancement/YFamily-ymjz.sgmodule) |  |
| [Drafts](https://yfamilys.com/module/drafts.module) | [YFamily-drafts.sgmodule](../Module/Enhancement/YFamily-drafts.sgmodule) |  |
| [叮叮水印相机](https://yfamilys.com/module/ddsyxj.module) | [YFamily-ddsyxj.sgmodule](../Module/Enhancement/YFamily-ddsyxj.sgmodule) |  |
| [Emote](https://yfamilys.com/module/emote.module) | [YFamily-emote.sgmodule](../Module/Enhancement/YFamily-emote.sgmodule) |  |
| [灵敢足迹](https://yfamilys.com/module/lgzj.module) | [YFamily-lgzj.sgmodule](../Module/Enhancement/YFamily-lgzj.sgmodule) |  |
| [7分钟HIIT运动](https://yfamilys.com/module/seven.module) | [YFamily-seven.sgmodule](../Module/Enhancement/YFamily-seven.sgmodule) |  |
| [私密相册管家](https://yfamilys.com/module/smxcgj.module) | [YFamily-smxcgj.sgmodule](../Module/Enhancement/YFamily-smxcgj.sgmodule) |  |
| [FitnessView](https://yfamilys.com/module/fnv.module) | [YFamily-fnv.sgmodule](../Module/Enhancement/YFamily-fnv.sgmodule) |  |
| [TODO清单](https://yfamilys.com/module/todo.module) | [YFamily-todo.sgmodule](../Module/Enhancement/YFamily-todo.sgmodule) |  |
| [淘票票评分](https://yfamilys.com/module/tpp.module) | [YFamily-tpp.sgmodule](../Module/Enhancement/YFamily-tpp.sgmodule) |  |
| [天天豆](https://yfamilys.com/module/ttd.module) | [YFamily-ttd.sgmodule](../Module/Enhancement/YFamily-ttd.sgmodule) |  |
| [咖映](https://yfamilys.com/module/ky.module) | [YFamily-ky.sgmodule](../Module/Enhancement/YFamily-ky.sgmodule) |  |
| [VCUS](https://yfamilys.com/module/vcus.module) | [YFamily-vcus.sgmodule](../Module/Enhancement/YFamily-vcus.sgmodule) |  |
| [傲软PDF编辑](https://yfamilys.com/module/arpdfbj.module) | [YFamily-arpdfbj.sgmodule](../Module/Enhancement/YFamily-arpdfbj.sgmodule) |  |
| [傲软投屏](https://yfamilys.com/module/artp.module) | [YFamily-artp.sgmodule](../Module/Enhancement/YFamily-artp.sgmodule) |  |
| [幻休](https://yfamilys.com/module/hx.module) | [YFamily-hx.sgmodule](../Module/Enhancement/YFamily-hx.sgmodule) |  |
| [绘影字幕](https://yfamilys.com/module/hyzm.module) | [YFamily-hyzm.sgmodule](../Module/Enhancement/YFamily-hyzm.sgmodule) |  |
| [汇中考](https://yfamilys.com/module/hzk.module) | [YFamily-hzk.sgmodule](../Module/Enhancement/YFamily-hzk.sgmodule) |  |
| [iScreen](https://yfamilys.com/module/iscreen.module) | [YFamily-iscreen.sgmodule](../Module/Enhancement/YFamily-iscreen.sgmodule) |  |
| [小组件盒子](https://yfamilys.com/module/xzjhz.module) | [YFamily-xzjhz.sgmodule](../Module/Enhancement/YFamily-xzjhz.sgmodule) |  |
| [佐糖](https://yfamilys.com/module/zt.module) | [YFamily-zt.sgmodule](../Module/Enhancement/YFamily-zt.sgmodule) |  |
| [飞鱼计划](https://yfamilys.com/module/fyjh.module) | [YFamily-fyjh.sgmodule](../Module/Enhancement/YFamily-fyjh.sgmodule) |  |
| [过期啦](https://yfamilys.com/module/gql.module) | [YFamily-gql.sgmodule](../Module/Enhancement/YFamily-gql.sgmodule) |  |
| [乃糖小组件](https://yfamilys.com/module/nt.module) | [YFamily-nt.sgmodule](../Module/Enhancement/YFamily-nt.sgmodule) |  |
| [一书一课](https://yfamilys.com/module/ysyk.module) | [YFamily-ysyk.sgmodule](../Module/Enhancement/YFamily-ysyk.sgmodule) |  |
| [充电助手](https://yfamilys.com/module/cdzs.module) | [YFamily-cdzs.sgmodule](../Module/Enhancement/YFamily-cdzs.sgmodule) |  |
| [电视家](https://yfamilys.com/module/dsj.module) | [YFamily-dsj.sgmodule](../Module/Enhancement/YFamily-dsj.sgmodule) |  |
| [Endel](https://yfamilys.com/module/endel.module) | [YFamily-endel.sgmodule](../Module/Enhancement/YFamily-endel.sgmodule) |  |
| [格至日记](https://yfamilys.com/module/gzrj.module) | [YFamily-gzrj.sgmodule](../Module/Enhancement/YFamily-gzrj.sgmodule) |  |
| [高德地图去广告](https://yfamilys.com/sgmodule/gddt.module) | [YFamily-gddt.sgmodule](../Module/AdBlock/YFamily-gddt.sgmodule) | 将误写的正则 script-path 修复为 pattern。 |
| [好事发生](https://yfamilys.com/module/hsfs.module) | [YFamily-hsfs.sgmodule](../Module/Enhancement/YFamily-hsfs.sgmodule) |  |
| [简讯](https://yfamilys.com/sgmodule/jianxun.module) | [YFamily-jianxun.sgmodule](../Module/Enhancement/YFamily-jianxun.sgmodule) |  |
| [可拍](https://yfamilys.com/module/kepai.module) | [YFamily-kepai.sgmodule](../Module/Enhancement/YFamily-kepai.sgmodule) |  |
| [Lifeviewer](https://yfamilys.com/module/lifeviewer.module) | [YFamily-lifeviewer.sgmodule](../Module/Enhancement/YFamily-lifeviewer.sgmodule) |  |
| [Relens](https://yfamilys.com/module/relens.module) | [YFamily-relens.sgmodule](../Module/Enhancement/YFamily-relens.sgmodule) |  |
| [Vivacut](https://yfamilys.com/module/vivacut.module) | [YFamily-vivacut.sgmodule](../Module/Enhancement/YFamily-vivacut.sgmodule) |  |
| [Watchout](https://yfamilys.com/module/watchout.module) | [YFamily-watchout.sgmodule](../Module/Enhancement/YFamily-watchout.sgmodule) |  |
| [无痕去水印](https://yfamilys.com/module/whqsy.module) | [YFamily-whqsy.sgmodule](../Module/Enhancement/YFamily-whqsy.sgmodule) |  |
| [一键换脸](https://yfamilys.com/module/yjhl.module) | [YFamily-yjhl.sgmodule](../Module/Enhancement/YFamily-yjhl.sgmodule) |  |
| [Styleart](https://yfamilys.com/module/styleart.module) | [YFamily-styleart.sgmodule](../Module/Enhancement/YFamily-styleart.sgmodule) |  |
| [7动](https://yfamilys.com/module/7dong.module) | [YFamily-7dong.sgmodule](../Module/Enhancement/YFamily-7dong.sgmodule) |  |
| [生活指数定时提醒](https://yfamilys.com/module/lifeindex.module) | [YFamily-lifeindex.sgmodule](../Module/Enhancement/YFamily-lifeindex.sgmodule) |  |
| [油价提醒](https://yfamilys.com/module/oil.module) | [YFamily-oil.sgmodule](../Module/Enhancement/YFamily-oil.sgmodule) |  |
| [海报工厂](https://yfamilys.com/module/hbgc.module) | [YFamily-hbgc.sgmodule](../Module/Enhancement/YFamily-hbgc.sgmodule) |  |
| [我的番茄](https://yfamilys.com/module/wdfq.module) | [YFamily-wdfq.sgmodule](../Module/Enhancement/YFamily-wdfq.sgmodule) |  |
| [FoMz](https://yfamilys.com/module/fomz.module) | [YFamily-fomz.sgmodule](../Module/Enhancement/YFamily-fomz.sgmodule) |  |
| [日杂相机](https://yfamilys.com/module/rzxj.module) | [YFamily-rzxj.sgmodule](../Module/Enhancement/YFamily-rzxj.sgmodule) |  |
| [古诗词大全](https://yfamilys.com/module/gscdq.module) | [YFamily-gscdq.sgmodule](../Module/Enhancement/YFamily-gscdq.sgmodule) |  |
| [Mondly](https://yfamilys.com/module/mondly.module) | [YFamily-mondly.sgmodule](../Module/Enhancement/YFamily-mondly.sgmodule) |  |
| [猫头鹰文件](https://yfamilys.com/module/mtywj.module) | [YFamily-mtywj.sgmodule](../Module/Enhancement/YFamily-mtywj.sgmodule) |  |
| [YouTube去广告](https://yfamilys.com/sgmodule/YouTubeAd.sgmodule) | [YFamily-YouTubeAd.sgmodule](../Module/AdBlock/YFamily-YouTubeAd.sgmodule) | 将 reject-200/reject-dict 转为等价 Map Local 响应。；补齐源文件缺少的脚本引擎、语言与开关参数默认值。 |
| [YouTube双字幕](https://yfamilys.com/module/ytbdualsub.module) | [YFamily-ytbdualsub.sgmodule](../Module/Enhancement/YFamily-ytbdualsub.sgmodule) |  |
| [汉堡儿童故事](https://yfamilys.com/module/hbetgs.module) | [YFamily-hbetgs.sgmodule](../Module/Enhancement/YFamily-hbetgs.sgmodule) |  |
| [iconKiller](https://yfamilys.com/module/iconkiller.module) | [YFamily-iconkiller.sgmodule](../Module/Enhancement/YFamily-iconkiller.sgmodule) |  |
| [一寸证件照](https://yfamilys.com/module/yczjz.module) | [YFamily-yczjz.sgmodule](../Module/Enhancement/YFamily-yczjz.sgmodule) |  |
| [中华诗词库](https://yfamilys.com/module/zhsck.module) | [YFamily-zhsck.sgmodule](../Module/Enhancement/YFamily-zhsck.sgmodule) |  |
| [字体册](https://yfamilys.com/module/ztc.module) | [YFamily-ztc.sgmodule](../Module/Enhancement/YFamily-ztc.sgmodule) |  |
| [配音](https://yfamilys.com/module/peiyin.module) | [YFamily-peiyin.sgmodule](../Module/Enhancement/YFamily-peiyin.sgmodule) |  |
| [AdGuard](https://yfamilys.com/module/adguard.module) | [YFamily-adguard.sgmodule](../Module/Enhancement/YFamily-adguard.sgmodule) |  |
| [阿里云盘签到](https://yfamilys.com/module/aliyun.module) | [YFamily-aliyun.sgmodule](../Module/Enhancement/YFamily-aliyun.sgmodule) |  |
| [爱提词](https://yfamilys.com/module/atc.module) | [YFamily-atc.sgmodule](../Module/Enhancement/YFamily-atc.sgmodule) |  |
| [Beelinguapp](https://yfamilys.com/module/beelinguapp.module) | [YFamily-beelinguapp.sgmodule](../Module/Enhancement/YFamily-beelinguapp.sgmodule) |  |
| [蛋啵](https://yfamilys.com/module/danbo.module) | [YFamily-danbo.sgmodule](../Module/Enhancement/YFamily-danbo.sgmodule) |  |
| [Happy:Days](https://yfamilys.com/module/happydays.module) | [YFamily-happydays.sgmodule](../Module/Enhancement/YFamily-happydays.sgmodule) |  |
| [Spark Mail](https://yfamilys.com/module/spark.module) | [YFamily-spark.sgmodule](../Module/Enhancement/YFamily-spark.sgmodule) |  |
| [VN视频剪辑](https://yfamilys.com/module/vn.module) | [YFamily-vn.sgmodule](../Module/Enhancement/YFamily-vn.sgmodule) |  |
| [小决定](https://yfamilys.com/module/xjd.module) | [YFamily-xjd.sgmodule](../Module/Enhancement/YFamily-xjd.sgmodule) |  |
| [Art Widget](https://yfamilys.com/module/artwidget.module) | [YFamily-artwidget.sgmodule](../Module/Enhancement/YFamily-artwidget.sgmodule) |  |
| [薄荷健康](https://yfamilys.com/module/bhjk.module) | [YFamily-bhjk.sgmodule](../Module/Enhancement/YFamily-bhjk.sgmodule) |  |
| [不折叠输入法](https://yfamilys.com/module/bzdsrf.module) | [YFamily-bzdsrf.sgmodule](../Module/Enhancement/YFamily-bzdsrf.sgmodule) |  |
| [才士题库](https://yfamilys.com/module/cstk.module) | [YFamily-cstk.sgmodule](../Module/Enhancement/YFamily-cstk.sgmodule) |  |
| [当燃](https://yfamilys.com/module/dangran.module) | [YFamily-dangran.sgmodule](../Module/Enhancement/YFamily-dangran.sgmodule) |  |
| [得间小说](https://yfamilys.com/module/djxs.module) | [YFamily-djxs.sgmodule](../Module/Enhancement/YFamily-djxs.sgmodule) |  |
| [大神水印](https://yfamilys.com/module/dssy.module) | [YFamily-dssy.sgmodule](../Module/Enhancement/YFamily-dssy.sgmodule) |  |
| [丁香医考](https://yfamilys.com/module/dxyk.module) | [YFamily-dxyk.sgmodule](../Module/Enhancement/YFamily-dxyk.sgmodule) |  |
| [电音阁DJ解锁](https://yfamilys.com/module/dygdj.module) | [YFamily-dygdj.sgmodule](../Module/Enhancement/YFamily-dygdj.sgmodule) |  |
| [饭橘减肥](https://yfamilys.com/module/fanju.module) | [YFamily-fanju.sgmodule](../Module/Enhancement/YFamily-fanju.sgmodule) |  |
| [分贝仪](https://yfamilys.com/module/fenbeiyi.module) | [YFamily-fenbeiyi.sgmodule](../Module/Enhancement/YFamily-fenbeiyi.sgmodule) |  |
| [高级恋爱话术](https://yfamilys.com/module/gjlahs.module) | [YFamily-gjlahs.sgmodule](../Module/Enhancement/YFamily-gjlahs.sgmodule) |  |
| [婚礼精选](https://yfamilys.com/module/hljx.module) | [YFamily-hljx.sgmodule](../Module/Enhancement/YFamily-hljx.sgmodule) |  |
| [画世界](https://yfamilys.com/module/huashijie.module) | [YFamily-huashijie.sgmodule](../Module/Enhancement/YFamily-huashijie.sgmodule) |  |
| [呼吸 小组件](https://yfamilys.com/module/hxxzj.module) | [YFamily-hxxzj.sgmodule](../Module/Enhancement/YFamily-hxxzj.sgmodule) |  |
| [简影](https://yfamilys.com/module/jianying.module) | [YFamily-jianying.sgmodule](../Module/Enhancement/YFamily-jianying.sgmodule) |  |
| [开心拍](https://yfamilys.com/module/kaixinpai.module) | [YFamily-kaixinpai.sgmodule](../Module/Enhancement/YFamily-kaixinpai.sgmodule) |  |
| [看剧学英语](https://yfamilys.com/module/kjxyy.module) | [YFamily-kjxyy.sgmodule](../Module/Enhancement/YFamily-kjxyy.sgmodule) |  |
| [Koan 提问日记](https://yfamilys.com/module/koan.module) | [YFamily-koan.sgmodule](../Module/Enhancement/YFamily-koan.sgmodule) |  |
| [蓝基因](https://yfamilys.com/module/lanjiyin.module) | [YFamily-lanjiyin.sgmodule](../Module/Enhancement/YFamily-lanjiyin.sgmodule) |  |
| [lUV-万能小组件](https://yfamilys.com/module/luv.module) | [YFamily-luv.sgmodule](../Module/Enhancement/YFamily-luv.sgmodule) |  |
| [薄荷壁纸](https://yfamilys.com/module/mint.module) | [YFamily-mint.sgmodule](../Module/Enhancement/YFamily-mint.sgmodule) |  |
| [MOJi辞書](https://yfamilys.com/module/moji.module) | [YFamily-moji.sgmodule](../Module/Enhancement/YFamily-moji.sgmodule) |  |
| [轻图](https://yfamilys.com/module/qingtu.module) | [YFamily-qingtu.sgmodule](../Module/Enhancement/YFamily-qingtu.sgmodule) |  |
| [趣铃](https://yfamilys.com/module/quling.module) | [YFamily-quling.sgmodule](../Module/Enhancement/YFamily-quling.sgmodule) |  |
| [趣拍](https://yfamilys.com/module/qupai.module) | [YFamily-qupai.sgmodule](../Module/Enhancement/YFamily-qupai.sgmodule) |  |
| [趣颜](https://yfamilys.com/module/quyan.module) | [YFamily-quyan.sgmodule](../Module/Enhancement/YFamily-quyan.sgmodule) |  |
| [Silimini](https://yfamilys.com/module/silimini.module) | [YFamily-silimini.sgmodule](../Module/Enhancement/YFamily-silimini.sgmodule) |  |
| [You're So Great](https://yfamilys.com/module/sogreat.module) | [YFamily-sogreat.sgmodule](../Module/Enhancement/YFamily-sogreat.sgmodule) |  |
| [TouchRetouch](https://yfamilys.com/module/touchretouch.module) | [YFamily-touchretouch.sgmodule](../Module/Enhancement/YFamily-touchretouch.sgmodule) |  |
| [Weather Fit](https://yfamilys.com/module/weatherfit.module) | [YFamily-weatherfit.sgmodule](../Module/Enhancement/YFamily-weatherfit.sgmodule) |  |
| [Wink](https://yfamilys.com/module/wink.module) | [YFamily-wink.sgmodule](../Module/Enhancement/YFamily-wink.sgmodule) |  |
| [问真八字](https://yfamilys.com/module/wzbz.module) | [YFamily-wzbz.sgmodule](../Module/Enhancement/YFamily-wzbz.sgmodule) |  |
| [习惯管家](https://yfamilys.com/module/xggj.module) | [YFamily-xggj.sgmodule](../Module/Enhancement/YFamily-xggj.sgmodule) |  |
| [小鸡专注](https://yfamilys.com/module/xjzz.module) | [YFamily-xjzz.sgmodule](../Module/Enhancement/YFamily-xjzz.sgmodule) |  |
| [小鹿声文](https://yfamilys.com/module/xlsw.module) | [YFamily-xlsw.sgmodule](../Module/Enhancement/YFamily-xlsw.sgmodule) |  |
| [熊猫睡眠](https://yfamilys.com/module/xmsm.module) | [YFamily-xmsm.sgmodule](../Module/Enhancement/YFamily-xmsm.sgmodule) |  |
| [小熊便签](https://yfamilys.com/module/xxbq.module) | [YFamily-xxbq.sgmodule](../Module/Enhancement/YFamily-xxbq.sgmodule) |  |
| [小熊录屏](https://yfamilys.com/module/xxlp.module) | [YFamily-xxlp.sgmodule](../Module/Enhancement/YFamily-xxlp.sgmodule) |  |
| [阅读记录](https://yfamilys.com/module/ydjl.module) | [YFamily-ydjl.sgmodule](../Module/Enhancement/YFamily-ydjl.sgmodule) |  |
| [一天阅读](https://yfamilys.com/module/ytyd.module) | [YFamily-ytyd.sgmodule](../Module/Enhancement/YFamily-ytyd.sgmodule) |  |
| [元气桌面壁纸](https://yfamilys.com/module/yuanqi.module) | [YFamily-yuanqi.sgmodule](../Module/Enhancement/YFamily-yuanqi.sgmodule) |  |
| [中华日历](https://yfamilys.com/module/zhrl.module) | [YFamily-zhrl.sgmodule](../Module/Enhancement/YFamily-zhrl.sgmodule) |  |
| [站酷高高手](https://yfamilys.com/module/zkggs.module) | [YFamily-zkggs.sgmodule](../Module/Enhancement/YFamily-zkggs.sgmodule) |  |
| [凹凸啦查妆](https://yfamilys.com/module/atlcz.module) | [YFamily-atlcz.sgmodule](../Module/Enhancement/YFamily-atlcz.sgmodule) |  |
| [安心天气](https://yfamilys.com/module/axtq.module) | [YFamily-axtq.sgmodule](../Module/Enhancement/YFamily-axtq.sgmodule) |  |
| [爱证件](https://yfamilys.com/module/azj.module) | [YFamily-azj.sgmodule](../Module/Enhancement/YFamily-azj.sgmodule) |  |
| [表格大师](https://yfamilys.com/module/bgds.module) | [YFamily-bgds.sgmodule](../Module/Enhancement/YFamily-bgds.sgmodule) |  |
| [超级简历](https://yfamilys.com/module/cjjl.module) | [YFamily-cjjl.sgmodule](../Module/Enhancement/YFamily-cjjl.sgmodule) |  |
| [Clica](https://yfamilys.com/module/clica.module) | [YFamily-clica.sgmodule](../Module/Enhancement/YFamily-clica.sgmodule) |  |
| [车票票](https://yfamilys.com/module/cpp.module) | [YFamily-cpp.sgmodule](../Module/Enhancement/YFamily-cpp.sgmodule) |  |
| [Currency](https://yfamilys.com/module/currency.module) | [YFamily-currency.sgmodule](../Module/Enhancement/YFamily-currency.sgmodule) |  |
| [查妆妆](https://yfamilys.com/module/czz.module) | [YFamily-czz.sgmodule](../Module/Enhancement/YFamily-czz.sgmodule) |  |
| [倒放挑战](https://yfamilys.com/module/dftz.module) | [YFamily-dftz.sgmodule](../Module/Enhancement/YFamily-dftz.sgmodule) |  |
| [电工计算器](https://yfamilys.com/module/dgjsj.module) | [YFamily-dgjsj.sgmodule](../Module/Enhancement/YFamily-dgjsj.sgmodule) |  |
| [Dofm](https://yfamilys.com/module/dofm.module) | [YFamily-dofm.sgmodule](../Module/Enhancement/YFamily-dofm.sgmodule) |  |
| [倒数鸭](https://yfamilys.com/module/dsy.module) | [YFamily-dsy.sgmodule](../Module/Enhancement/YFamily-dsy.sgmodule) |  |
| [多漫](https://yfamilys.com/module/duoman.module) | [YFamily-duoman.sgmodule](../Module/Enhancement/YFamily-duoman.sgmodule) |  |
| [DVD相机](https://yfamilys.com/module/dvd.module) | [YFamily-dvd.sgmodule](../Module/Enhancement/YFamily-dvd.sgmodule) |  |
| [Flowkey钢琴](https://yfamilys.com/module/flowkey.module) | [YFamily-flowkey.sgmodule](../Module/Enhancement/YFamily-flowkey.sgmodule) |  |
| [翻译全能王](https://yfamilys.com/module/fyqnw.module) | [YFamily-fyqnw.sgmodule](../Module/Enhancement/YFamily-fyqnw.sgmodule) |  |
| [工地记工](https://yfamilys.com/module/gdrj.module) | [YFamily-gdrj.sgmodule](../Module/Enhancement/YFamily-gdrj.sgmodule) |  |
| [瓜瓜龙启蒙](https://yfamilys.com/module/gglqm.module) | [YFamily-gglqm.sgmodule](../Module/Enhancement/YFamily-gglqm.sgmodule) |  |
| [故事飞船](https://yfamilys.com/module/gsfc.module) | [YFamily-gsfc.sgmodule](../Module/Enhancement/YFamily-gsfc.sgmodule) |  |
| [GUGA一超级白板](https://yfamilys.com/module/guga.module) | [YFamily-guga.sgmodule](../Module/Enhancement/YFamily-guga.sgmodule) |  |
| [慧考智学](https://yfamilys.com/module/hkzx.module) | [YFamily-hkzx.sgmodule](../Module/Enhancement/YFamily-hkzx.sgmodule) |  |
| [海豚儿童英语](https://yfamilys.com/module/htetyy.module) | [YFamily-htetyy.sgmodule](../Module/Enhancement/YFamily-htetyy.sgmodule) |  |
| [减脂食谱](https://yfamilys.com/module/jfsp.module) | [YFamily-jfsp.sgmodule](../Module/Enhancement/YFamily-jfsp.sgmodule) |  |
| [建工计算器](https://yfamilys.com/module/jgjsq.module) | [YFamily-jgjsq.sgmodule](../Module/Enhancement/YFamily-jgjsq.sgmodule) |  |
| [记乎](https://yfamilys.com/module/jihu.module) | [YFamily-jihu.sgmodule](../Module/Enhancement/YFamily-jihu.sgmodule) |  |
| [极简日记](https://yfamilys.com/module/jjrj.module) | [YFamily-jjrj.sgmodule](../Module/Enhancement/YFamily-jjrj.sgmodule) |  |
| [极简时钟](https://yfamilys.com/module/jjsz.module) | [YFamily-jjsz.sgmodule](../Module/Enhancement/YFamily-jjsz.sgmodule) |  |
| [简易表格](https://yfamilys.com/module/jybg.module) | [YFamily-jybg.sgmodule](../Module/Enhancement/YFamily-jybg.sgmodule) |  |
| [九州短剧](https://yfamilys.com/module/jzdj.module) | [YFamily-jzdj.sgmodule](../Module/Enhancement/YFamily-jzdj.sgmodule) |  |
| [快影](https://yfamilys.com/module/kuaiying.module) | [YFamily-kuaiying.sgmodule](../Module/Enhancement/YFamily-kuaiying.sgmodule) |  |
| [徕卡水印相机](https://yfamilys.com/module/laika.module) | [YFamily-laika.sgmodule](../Module/Enhancement/YFamily-laika.sgmodule) |  |
| [灵敢提词器](https://yfamilys.com/module/lgtcq.module) | [YFamily-lgtcq.sgmodule](../Module/Enhancement/YFamily-lgtcq.sgmodule) |  |
| [蓝基因](https://yfamilys.com/module/ljy.module) | [YFamily-ljy.sgmodule](../Module/Enhancement/YFamily-ljy.sgmodule) |  |
| [乐刷短剧](https://yfamilys.com/module/lsdj.module) | [YFamily-lsdj.sgmodule](../Module/Enhancement/YFamily-lsdj.sgmodule) |  |
| [录音机](https://yfamilys.com/module/lyj.module) | [YFamily-lyj.sgmodule](../Module/Enhancement/YFamily-lyj.sgmodule) |  |
| [录音专业版](https://yfamilys.com/module/lyzyb.module) | [YFamily-lyzyb.sgmodule](../Module/Enhancement/YFamily-lyzyb.sgmodule) |  |
| [梦剧场](https://yfamilys.com/module/mjc.module) | [YFamily-mjc.sgmodule](../Module/Enhancement/YFamily-mjc.sgmodule) |  |
| [OneTodo](https://yfamilys.com/module/onetodo.module) | [YFamily-onetodo.sgmodule](../Module/Enhancement/YFamily-onetodo.sgmodule) |  |
| [派客](https://yfamilys.com/module/paike.module) | [YFamily-paike.sgmodule](../Module/Enhancement/YFamily-paike.sgmodule) |  |
| [PhotoRoom](https://yfamilys.com/module/photoroom.module) | [YFamily-photoroom.sgmodule](../Module/Enhancement/YFamily-photoroom.sgmodule) |  |
| [普通话测试](https://yfamilys.com/module/pthcs.module) | [YFamily-pthcs.sgmodule](../Module/Enhancement/YFamily-pthcs.sgmodule) |  |
| [千本笔记](https://yfamilys.com/module/qbbj.module) | [YFamily-qbbj.sgmodule](../Module/Enhancement/YFamily-qbbj.sgmodule) |  |
| [情侣飞行棋](https://yfamilys.com/module/qlfxq.module) | [YFamily-qlfxq.sgmodule](../Module/Enhancement/YFamily-qlfxq.sgmodule) |  |
| [全民幸福社](https://yfamilys.com/module/qmxfs.module) | [YFamily-qmxfs.sgmodule](../Module/Enhancement/YFamily-qmxfs.sgmodule) |  |
| [瑞网微视](https://yfamilys.com/module/rwws.module) | [YFamily-rwws.sgmodule](../Module/Enhancement/YFamily-rwws.sgmodule) |  |
| [时光序](https://yfamilys.com/module/sgx.module) | [YFamily-sgx.sgmodule](../Module/Enhancement/YFamily-sgx.sgmodule) |  |
| [手机通话录音机](https://yfamilys.com/module/sjthly.module) | [YFamily-sjthly.sgmodule](../Module/Enhancement/YFamily-sjthly.sgmodule) |  |
| [Smart Al](https://yfamilys.com/module/smartai.module) | [YFamily-smartai.sgmodule](../Module/Enhancement/YFamily-smartai.sgmodule) |  |
| [SODA相机](https://yfamilys.com/module/soda.module) | [YFamily-soda.sgmodule](../Module/Enhancement/YFamily-soda.sgmodule) |  |
| [通话录音](https://yfamilys.com/module/thly.module) | [YFamily-thly.sgmodule](../Module/Enhancement/YFamily-thly.sgmodule) |  |
| [套路键盘](https://yfamilys.com/module/tljp.module) | [YFamily-tljp.sgmodule](../Module/Enhancement/YFamily-tljp.sgmodule) |  |
| [ToonMe卡通头像](https://yfamilys.com/module/toonme.module) | [YFamily-toonme.sgmodule](../Module/Enhancement/YFamily-toonme.sgmodule) |  |
| [Wake瑜伽](https://yfamilys.com/module/wakeyj.module) | [YFamily-wakeyj.sgmodule](../Module/Enhancement/YFamily-wakeyj.sgmodule) |  |
| [五年日记本](https://yfamilys.com/module/wnrjb.module) | [YFamily-wnrjb.sgmodule](../Module/Enhancement/YFamily-wnrjb.sgmodule) |  |
| [万源阅读](https://yfamilys.com/module/wnyd.module) | [YFamily-wnyd.sgmodule](../Module/Enhancement/YFamily-wnyd.sgmodule) |  |
| [小伴龙学数学](https://yfamilys.com/module/xblxsx.module) | [YFamily-xblxsx.sgmodule](../Module/Enhancement/YFamily-xblxsx.sgmodule) |  |
| [小熊油耗](https://yfamilys.com/module/xxyh.module) | [YFamily-xxyh.sgmodule](../Module/Enhancement/YFamily-xxyh.sgmodule) |  |
| [小鹦看看](https://yfamilys.com/module/xykk.module) | [YFamily-xykk.sgmodule](../Module/Enhancement/YFamily-xykk.sgmodule) |  |
| [亚瑟浏览器](https://yfamilys.com/module/yase.module) | [YFamily-yase.sgmodule](../Module/Enhancement/YFamily-yase.sgmodule) |  |
| [易截图2](https://yfamilys.com/module/yjt2.module) | [YFamily-yjt2.sgmodule](../Module/Enhancement/YFamily-yjt2.sgmodule) |  |
| [医考帮](https://yfamilys.com/module/ykb.module) | [YFamily-ykb.sgmodule](../Module/Enhancement/YFamily-ykb.sgmodule) |  |
| [一起欺词](https://yfamilys.com/module/yqqc.module) | [YFamily-yqqc.sgmodule](../Module/Enhancement/YFamily-yqqc.sgmodule) |  |
| [一万年日记](https://yfamilys.com/module/ywnrj.module) | [YFamily-ywnrj.sgmodule](../Module/Enhancement/YFamily-ywnrj.sgmodule) |  |
| [证件照高清版](https://yfamilys.com/module/zjzgqb.module) | [YFamily-zjzgqb.sgmodule](../Module/Enhancement/YFamily-zjzgqb.sgmodule) |  |
| [朝暮计划](https://yfamilys.com/module/zmjh.module) | [YFamily-zmjh.sgmodule](../Module/Enhancement/YFamily-zmjh.sgmodule) |  |
| [智能视频抠图](https://yfamilys.com/module/znspkt.module) | [YFamily-znspkt.sgmodule](../Module/Enhancement/YFamily-znspkt.sgmodule) |  |
| [指南针定位](https://yfamilys.com/module/znzdw.module) | [YFamily-znzdw.sgmodule](../Module/Enhancement/YFamily-znzdw.sgmodule) |  |
| [真题伴侣](https://yfamilys.com/module/ztbl.module) | [YFamily-ztbl.sgmodule](../Module/Enhancement/YFamily-ztbl.sgmodule) | 注释误入 Script 段的 mobile.php 文本。 |
| [真心话大冒险](https://yfamilys.com/module/zxhdmx.module) | [YFamily-zxhdmx.sgmodule](../Module/Enhancement/YFamily-zxhdmx.sgmodule) |  |
| [杂志天下](https://yfamilys.com/module/zztx.module) | [YFamily-zztx.sgmodule](../Module/Enhancement/YFamily-zztx.sgmodule) |  |
