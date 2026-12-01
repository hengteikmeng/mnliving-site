"""MN Living website (mnliving.my) static builder. Owner-focused, Trion @ KL.
Run: python -I build_site.py  -> writes site/ (GitHub Pages root).
Facts (checked 30/11/2026, Airbnb host dashboard, past 365 days): Superhost, 17 listings,
89% occupancy, 352 stays, 91.8% five star, 0% cancellation. Public site: no guarantee amount,
no split %, no cleaning fee, no guest screening claim, no room swap, no "low season monthly".
"""
import json, re, shutil
from articles import A as ARTICLES, UPDATED
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE / "site"
DL = Path(r"C:/Users/teikm/Downloads")
PH = DL / "mn_photos"
UN = DL / "mn_posts/owner_proposal/units"
RV = DL / "mn_posts/owner_proposal/reviews"
LOGO = Path(r"C:/Users/teikm/OneDrive/Desktop/MN-Living-Expense-Bot/whatsapp_bridge/logo.png")
DOMAIN = "https://mnliving.my"
WA1, WA2 = "60174838187", "601115533366"
EMAIL = "mnlivingofficial@gmail.com"
SAME_AS = ["https://www.facebook.com/profile.php?id=61573324260833",
           "https://www.instagram.com/mnlivingmalaysia/",
           "https://www.youtube.com/@MNLiving"]
AS_OF = {"en": "Past 12 months, as of Nov 2026", "zh": "过去 12 个月，截至 2026 年 11 月", "ms": "12 bulan lepas, setakat Nov 2026"}

TILES = [
    (PH / "A-18-05_2BR/web/trion2bdr-2.jpg", "工业红砖风 · 两房", "Urban Loft · 2BR", "Loft Bandar · 2 Bilik"),
    (PH / "B-34-09_Studio/web/trion2-4.jpg", "日式禅意 · Studio", "Sage Japandi · Studio", "Japandi Sage · Studio"),
    (PH / "B-34-09_1BR/web/trion1-5.jpg", "京都和风 · 一房", "Kyoto Shoji · 1BR", "Kyoto Shoji · 1 Bilik"),
    (UN / "arch_studio.jpg", "拱门奶油风 · Studio", "Arch Cream · Studio", "Arch Krim · Studio"),
    (UN / "skyline_1br.jpg", "高楼城景 · 一房", "Skyline View · 1BR", "Pemandangan Bandar · 1 Bilik"),
    (UN / "cozy_studio_c.jpg", "温馨奶白 · Studio", "Cozy Cream · Studio", "Krim Selesa · Studio"),
    (UN / "anime_studio.jpg", "动漫主题 · Studio", "Anime Theme · Studio", "Tema Anime · Studio"),
    (UN / "muji_1br.jpg", "无印原木风 · 一房", "Muji Wood · 1BR", "Kayu Muji · 1 Bilik"),
    (UN / "modern_1br_a.jpg", "现代简约 · 一房", "Modern Minimal · 1BR", "Moden Minimal · 1 Bilik"),
    (UN / "bright_studio.jpg", "艺术主题 · Studio", "Art Theme · Studio", "Tema Seni · Studio"),
    (UN / "cityview_1br.jpg", "城景奶油风 · 一房", "City View Cream · 1BR", "Krim Pemandangan · 1 Bilik"),
    (PH / "A-18-05_2BR/web/trion2bdr-7.jpg", "清爽双床 · 两房卧室", "Twin Bedroom · 2BR", "Bilik Kembar · 2 Bilik"),
]
REVIEWS = ["1_anis", "2_joanne", "3_yoo", "4_eric", "5_husna", "6_aliff", "7_monika", "8_tiara"]
HERO = PH / "A-18-05_2BR/web/trion2bdr-2.jpg"
ABOUT = PH / "B-34-09_1BR/web/trion1-17.jpg"

T = {
"en": dict(
    lang="en", path="/", htmllang="en",
    title="MN Living | Trion KL & KL48 Airbnb Operator, Superhost Management",
    desc="MN Living manages Airbnb units at Trion @ KL and now KL48 next door (Jalan Sungai Besi, Chan Sow Lin). Superhost, 17 listings, 89% occupancy in the past 12 months. Own cleaning team and technician on site. Guaranteed return for selected 2R2B units.",
    nav=("Why us", "How it works", "Units", "Reviews", "FAQ"),
    eyebrow="TRION @ KL · KL48 AIRBNB MANAGEMENT",
    h1="Your Trion unit, run by the team that is at Trion every day",
    sub="We manage short stay units only at Trion @ KL and keep it to close to 20 listings, so every unit gets real attention. Airbnb Superhost, our own cleaning team and technician on site, a clear statement every month.",
    cta="WhatsApp us for a free estimate", cta2="See our units",
    stats=[("Superhost", "Airbnb Superhost"), ("17", "listings at Trion"), ("89%", "occupancy"), ("352", "stays"), ("0%", "cancellations")],
    why_h="Why our bookings stay steady",
    why=[("Focus, not volume", "Close to 20 listings, only at Trion. We spend our time raising occupancy and fixing the small things that cost a star, before they turn into reviews."),
         ("High rating, ranked higher", "Over 90% of our guests leave five stars. Airbnb ranks well rated listings first, so our units are seen first."),
         ("We know Trion", "We know what Trion guests want and how each tower works. Setup, photos and pricing are made to stand out from the same layouts nearby."),
         ("Repeat and direct guests", "Many guests come back every time they are in KL, and some book with us directly.")],
    kl_h="Now taking KL48 units",
    kl_p="KL48 is right next to Trion, so the same cleaning team and technician can look after it every day. We are taking a small number of KL48 units first, with the same light setup and monthly statement. KL48 owners, WhatsApp us for a free viewing.",
    setup_h="Light setup, not heavy renovation",
    setup_p="Some operators ask for themed homestays with heavy renovation. After they leave, the unit is hard to rent out long term. We do the opposite.",
    setup=[("Decoration over renovation", "We spend on furniture, lighting and soft decor, not on breaking walls or built ins. Lower setup cost, faster payback."),
           ("Your style, your budget", "Moody, minimal or budget friendly, we style it the way you want. Most owners choose a budget setup."),
           ("Switch to long term anytime", "Nothing that locks you in. If you later want a long term tenant, the unit is ready as it is.")],
    worry_h="What owners worry about, and what we do",
    worry=[("Big operators run hundreds of units and don't focus on yours", "We are not a big company. We take a small number of units and look after each one hands on."),
           ("Operators only take a share, so they don't put in effort", "Our income depends on your unit doing well. Pricing, cleaning, repairs and photos are all done properly."),
           ("Accounts are not transparent", "A monthly statement: bookings, platform fees and costs, line by line."),
           ("Nobody takes responsibility when something goes wrong", "Our own team at Trion checks every unit with an SOP. Issues are settled the same day and reported to you."),
           ("Locked into a long contract", "No long lock in. Give 60 days notice to take your unit back."),
           ("Aircond breaks mid stay and the TNB bill keeps rising", "Every aircond is washed every 6 to 8 months on a schedule and logged. Most operators wait for a guest to complain, because it needs a management permit, a key handover and a free date. By then the guest may leave in two days or sit waiting for the technician. We plan it ahead: lower bills, fewer repairs, no bad reviews."),
           ("Heavy renovation that only suits a homestay", "Light setup, mostly decoration. Your unit can go back to long term rent at any time.")],
    worry_c=("Owner concern", "Our approach"),
    how_h="How it works",
    steps=[("Free viewing", "We see your unit and tell you honestly if short stay suits it and what it may earn. If it doesn't, we say so."),
           ("Setup plan", "An Airbnb friendly furnishing list and budget. Order the items yourself with your own money, or let us buy everything for you with every receipt attached."),
           ("Photos and listing", "Professional photos, listing written and priced by us, bookings open."),
           ("Daily operations", "Guest messages, check in and out, cleaning and repairs. A monthly statement for you.")],
    g_h="Guaranteed return for selected 2R2B units",
    g_p="For 2 bedroom 2 bathroom units at Trion we can offer a guaranteed monthly return, on our setup plan. Places are limited. WhatsApp us for the terms.",
    units_h="Units we set up at Trion, every one different",
    rev_h="What guests say about us", rev_note="Real Airbnb reviews (screenshots, guest photos blurred)",
    faq_h="Common questions",
    faq=[("Which buildings do you manage?", "Trion @ KL, and now KL48 right next door, both on Jalan Sungai Besi, Chan Sow Lin, Kuala Lumpur. We stay in these two buildings so our cleaning team and technician can be there every day."),
         ("How long is the contract?", "No long lock in. Give 60 days notice. Confirmed bookings are completed before handover, and no new bookings are taken after notice."),
         ("Can I stay in my own unit sometimes?", "Yes. Tell us in advance and we block those dates."),
         ("How is income calculated?", "Every month you get a statement: booking income less platform fees and costs, split as agreed in the agreement."),
         ("Do I have to buy furniture from you?", "No, it is your choice. You can order with your own money, or we buy for you and attach every receipt, so you see exactly what each item cost."),
         ("I own a unit at KL48. Can you manage it?", "Yes. We are taking a small number of KL48 units now. WhatsApp us for a free viewing and an honest estimate."),
         ("Do I need a big renovation?", "No. We keep renovation light and spend on decoration instead, in the style and budget you choose. If you later switch to long term rent, the unit is ready."),
         ("How do you keep the electricity bill down?", "Every aircond is serviced every 6 to 8 months on a schedule, with a record per unit. Clean units use less power and break down less, so the TNB bill stays under control and guests don't complain."),
         ("What if the unit is damaged?", "We check the unit after every stay, claim from the guest and Airbnb's AirCover for Hosts, and arrange repairs."),
         ("What if building management bans short stays?", "If the JMB/MC bans short stays, either side may end the agreement without penalty.")],
    cta_h="Curious what your Trion unit could earn?", cta_p="WhatsApp us. We will look at your unit and give you an honest estimate, free.",
    guest_h="Staying at Trion?", guest_p="Guests can book our units on Airbnb, or WhatsApp us for longer stays.",
    foot="MN Living Management Services (SSM 202603033891). Short stay management at Trion @ KL and KL48, Jalan Sungai Besi, Chan Sow Lin, 55200 Kuala Lumpur.",
    fine="Guarantee and profit share follow the signed agreement.",
    wa_text="Hi MN Living, I own a unit at Trion and would like an estimate.",
),
"zh": dict(
    lang="zh", path="/zh/", htmllang="zh-Hans",
    title="Trion KL 和 KL48 Airbnb 托管 | MN Living 超赞房东团队",
    desc="MN Living 专做 Trion @ KL，现在开始接隔壁 KL48（Jalan Sungai Besi，Chan Sow Lin）的 Airbnb 短租托管。超赞房东，17 个房源，过去 12 个月入住率 89%。自己的清洁团队和维修师傅在楼下。两房两厕可谈保底回报。",
    nav=("为什么选我们", "合作流程", "单位", "住客评价", "常见问题"),
    eyebrow="TRION @ KL · KL48 短租托管",
    h1="你的 Trion 单位，交给每天都在 Trion 的团队",
    sub="我们只做 Trion @ KL，房源控制在 20 个左右，不贪多，每间都顾得到。Airbnb 超赞房东，自己的清洁团队和维修师傅就在楼下，每个月给你一份清楚的明细。",
    cta="WhatsApp 免费估算", cta2="看我们的单位",
    stats=[("Superhost", "Airbnb 超赞房东"), ("17", "个 Trion 房源"), ("89%", "入住率"), ("352", "组住客"), ("0%", "取消率")],
    why_h="为什么我们的订房稳",
    why=[("专注，不贪多", "只做 Trion，房源接近 20 个。心思花在提高入住率，把会扣星的小问题提前处理掉，不让它变成差评。"),
         ("评分高，排名前", "九成以上住客给五星。Airbnb 会把高评分的房源排在前面，住客先看到我们。"),
         ("熟悉 Trion", "知道 Trion 的住客要什么、每栋楼怎么运作。布置、照片、定价都做得比同户型的房源出色。"),
         ("回头客和熟客", "很多住客每次来 KL 都回来住，也有熟客直接找我们订房。")],
    kl_h="KL48 开始接单位了",
    kl_p="KL48 就在 Trion 隔壁，同一组清洁团队和维修师傅每天都能照顾到。我们先接少量 KL48 单位，一样少装修多布置，一样每月明细。KL48 屋主欢迎 WhatsApp 我们免费看房。",
    setup_h="少装修，多布置",
    setup_p="有些托管要你把单位做成主题民宿，大装修。之后不做了，单位很难再租给长租客。我们反过来做。",
    setup=[("布置多过装修", "钱花在家具、灯光、软装上，不打墙、不做死的柜子。开办费低，回本快。"),
           ("照你的风格和预算", "想要 moody 风、简约风或省钱的布置都可以，我们照你的意思做。大部分屋主选省钱版。"),
           ("随时转回长租", "没有把你绑死的装修。以后想租给长租客，单位直接就能租。")],
    worry_h="屋主最担心的，我们怎么做",
    worry=[("大公司管几百间，没空顾你的单位", "我们不是大公司，只做少量单位，每间亲手打理。"),
           ("托管只拿分成，不用心", "我们的收入跟你的单位表现绑在一起；定价、清洁、维修、拍照每样都认真做。"),
           ("账目不透明", "每月一份明细：订房、平台费、开销逐条列出。"),
           ("出了问题没人负责", "自己的团队在 Trion，按 SOP 检查每间单位，有问题当天解决并告诉你。"),
           ("被长约绑住", "不绑长约。想收回单位，提前 60 天通知即可。"),
           ("冷气住到一半坏掉，电费越来越高", "每台冷气照时间表 6 到 8 个月洗一次，都有记录。很多同行嫌麻烦，洗冷气要跟管理处申请、交钥匙、约时间，所以等客人投诉才叫师傅，那时客人可能只住两天，或要留在房里等。我们提前排好：电费低、少维修、不留差评。"),
           ("大装修做成民宿，以后不好租", "少装修、多布置，单位随时可以转回长租。")],
    worry_c=("屋主的担心", "我们怎么做"),
    how_h="合作流程",
    steps=[("免费看房", "先看单位，老实告诉你适不适合做短租、大概能做多少。不适合就直说。"),
           ("布置方案", "给你 Airbnb 友好的布置清单和预算。你可以自己出钱下单，也可以交给我们代买，每一张收据都附上。"),
           ("拍照上架", "专业拍照，我们写房源、定价格、开始接单。"),
           ("日常运营", "住客沟通、入住退房、清洁、维修；每月给你明细。")],
    g_h="两房两厕可谈保底回报",
    g_p="Trion 的两房两厕单位，照我们的方案布置，可以谈每月保底回报，名额有限。条件请 WhatsApp 我们。",
    units_h="我们在 Trion 布置的单位：每间风格不同",
    rev_h="住客怎么说我们", rev_note="Airbnb 真实评价截图（住客头像已模糊）",
    faq_h="常见问题",
    faq=[("你们做哪几栋？", "Trion @ KL，现在加上隔壁的 KL48，都在吉隆坡 Jalan Sungai Besi，Chan Sow Lin。我们只做这两栋，清洁团队和维修师傅每天都能在楼里。"),
         ("要签多久？", "不绑长约。想收回单位，提前 60 天通知。已确认的订单照常住完再交还，收到通知起不再接新单。"),
         ("我自己想住几天可以吗？", "可以，提前告诉我们，我们把那几天关掉不接单。"),
         ("钱怎么算？", "每月给你明细：订房收入扣除平台费和开销后，按协议约定分配。"),
         ("家具一定要跟你们买吗？", "不用，你自己决定。可以自己出钱下单，也可以让我们帮你买，每一样都附收据，花多少钱一清二楚。"),
         ("我在 KL48 有单位，可以托管吗？", "可以。我们现在开始接少量 KL48 单位，WhatsApp 我们免费看房，老实给你估算。"),
         ("需要大装修吗？", "不需要。我们少装修，钱花在布置上，风格和预算照你的意思。以后想转回长租，单位直接就能租。"),
         ("电费怎么控制？", "每台冷气照时间表 6 到 8 个月洗一次，每间都有记录。冷气干净比较省电、少坏，TNB 电费控制得住，客人也不会投诉没冷气。"),
         ("单位被弄坏怎么办？", "每次退房都检查，有损坏我们向住客和 Airbnb 的房东保障（AirCover）申请，并安排维修。"),
         ("管理处禁止短租怎么办？", "如管理处（JMB/MC）规定禁止短租，双方可以无罚解约。")],
    cta_h="想知道你的 Trion 单位大概能做多少？", cta_p="WhatsApp 我们，我们看过单位后老实给你估算，免费。",
    guest_h="想住 Trion？", guest_p="住客可以在 Airbnb 订我们的单位，长住请直接 WhatsApp 我们。",
    foot="MN Living Management Services（SSM 202603033891）。Trion @ KL 和 KL48 短租托管，Jalan Sungai Besi，Chan Sow Lin，55200 吉隆坡。",
    fine="保底及分成条件以双方签署的协议为准。",
    wa_text="你好 MN Living，我在 Trion 有单位，想了解托管和估算。",
),
"ms": dict(
    lang="ms", path="/ms/", htmllang="ms",
    title="Pengurusan Airbnb Trion KL & KL48 | MN Living, Superhost",
    desc="MN Living urus unit Airbnb di Trion @ KL dan kini KL48 bersebelahan (Jalan Sungai Besi, Chan Sow Lin). Superhost, 17 listing, kadar penghunian 89% dalam 12 bulan lepas. Pasukan cleaning dan juruteknik sendiri di Trion. Pulangan terjamin untuk unit 2 bilik 2 bilik air terpilih.",
    nav=("Kenapa kami", "Cara kerja", "Unit", "Ulasan", "Soalan"),
    eyebrow="PENGURUSAN AIRBNB TRION @ KL · KL48",
    h1="Unit Trion anda, diurus oleh pasukan yang ada di Trion setiap hari",
    sub="Kami urus unit sewa pendek hanya di Trion @ KL dan hadkan kepada hampir 20 listing, supaya setiap unit dijaga betul. Airbnb Superhost, pasukan cleaning dan juruteknik sendiri di bangunan, penyata jelas setiap bulan.",
    cta="WhatsApp untuk anggaran percuma", cta2="Lihat unit kami",
    stats=[("Superhost", "Airbnb Superhost"), ("17", "listing di Trion"), ("89%", "penghunian"), ("352", "penginapan"), ("0%", "pembatalan")],
    why_h="Kenapa tempahan kami stabil",
    why=[("Fokus, bukan banyak", "Hampir 20 listing, hanya di Trion. Masa kami untuk naikkan kadar penghunian dan baiki perkara kecil yang boleh kurangkan bintang, sebelum jadi ulasan."),
         ("Rating tinggi, kedudukan atas", "Lebih 90% tetamu beri lima bintang. Airbnb susun listing rating tinggi di atas, jadi unit kami dilihat dahulu."),
         ("Kami kenal Trion", "Kami tahu apa tetamu Trion mahu dan cara setiap menara berfungsi. Susun atur, gambar dan harga dibuat supaya menonjol."),
         ("Tetamu berulang dan terus", "Ramai tetamu kembali setiap kali ke KL, dan ada yang tempah terus dengan kami.")],
    kl_h="Kini terima unit KL48",
    kl_p="KL48 betul betul bersebelahan Trion, jadi pasukan cleaning dan juruteknik yang sama boleh jaga setiap hari. Kami ambil sebilangan kecil unit KL48 dahulu, dengan susun atur ringan dan penyata bulanan yang sama. Pemilik KL48, WhatsApp kami untuk lawatan percuma.",
    setup_h="Susun atur ringan, bukan renovasi besar",
    setup_p="Sesetengah operator minta homestay bertema dengan renovasi besar. Selepas itu, unit sukar disewa jangka panjang. Kami buat sebaliknya.",
    setup=[("Hiasan lebih daripada renovasi", "Belanja pada perabot, lampu dan hiasan, bukan pecah dinding atau kabinet binaan. Kos permulaan rendah, pulangan lebih cepat."),
           ("Gaya dan bajet anda", "Moody, minimal atau jimat, kami gayakan ikut kehendak anda. Kebanyakan pemilik pilih susun atur jimat."),
           ("Tukar ke sewa jangka panjang bila bila", "Tiada apa yang mengikat anda. Jika mahu penyewa jangka panjang nanti, unit sedia seperti sedia ada.")],
    worry_h="Kebimbangan pemilik, dan cara kami",
    worry=[("Operator besar urus ratusan unit, tak fokus pada unit anda", "Kami bukan syarikat besar. Kami ambil sebilangan kecil unit dan jaga setiap satu sendiri."),
           ("Operator hanya ambil bahagian, jadi tak bersungguh", "Pendapatan kami bergantung pada prestasi unit anda. Harga, cleaning, pembaikan dan gambar semua dibuat dengan betul."),
           ("Akaun tidak telus", "Penyata bulanan: tempahan, yuran platform dan kos, satu demi satu."),
           ("Tiada siapa bertanggungjawab bila ada masalah", "Pasukan kami di Trion periksa setiap unit ikut SOP. Masalah selesai hari yang sama dan dilaporkan kepada anda."),
           ("Terikat kontrak panjang", "Tiada kontrak terikat. Beri notis 60 hari untuk ambil semula unit."),
           ("Aircond rosak semasa tetamu menginap dan bil TNB terus naik", "Setiap aircond dicuci setiap 6 hingga 8 bulan mengikut jadual dan direkodkan. Ramai operator tunggu aduan kerana perlu permit pengurusan, serah kunci dan cari tarikh, dan masa itu tetamu mungkin tinggal dua malam sahaja atau terpaksa tunggu juruteknik. Kami rancang awal: bil lebih rendah, kurang pembaikan, tiada ulasan buruk."),
           ("Renovasi besar yang hanya sesuai untuk homestay", "Susun atur ringan, kebanyakannya hiasan. Unit boleh kembali ke sewa jangka panjang bila bila masa.")],
    worry_c=("Kebimbangan pemilik", "Cara kami"),
    how_h="Cara kerja",
    steps=[("Lawatan percuma", "Kami lihat unit anda dan beritahu dengan jujur sama ada sesuai untuk sewa pendek dan anggaran pendapatan."),
           ("Pelan susun atur", "Senarai perabot mesra Airbnb dan bajet. Anda boleh tempah sendiri dengan wang anda, atau kami belikan untuk anda dengan setiap resit dilampirkan."),
           ("Gambar dan listing", "Gambar profesional, listing dan harga kami uruskan, tempahan dibuka."),
           ("Operasi harian", "Mesej tetamu, check in dan out, cleaning dan pembaikan. Penyata bulanan untuk anda.")],
    g_h="Pulangan terjamin untuk unit 2 bilik 2 bilik air terpilih",
    g_p="Untuk unit 2 bilik 2 bilik air di Trion, kami boleh tawarkan pulangan bulanan terjamin, ikut pelan susun atur kami. Tempat terhad. WhatsApp kami untuk syarat.",
    units_h="Unit yang kami susun di Trion, setiap satu berbeza",
    rev_h="Kata tetamu tentang kami", rev_note="Ulasan Airbnb sebenar (tangkapan skrin, gambar tetamu dikaburkan)",
    faq_h="Soalan lazim",
    faq=[("Bangunan mana yang anda urus?", "Trion @ KL, dan kini KL48 bersebelahan, kedua dua di Jalan Sungai Besi, Chan Sow Lin, Kuala Lumpur. Kami kekal di dua bangunan ini supaya pasukan cleaning dan juruteknik ada setiap hari."),
         ("Berapa lama kontrak?", "Tiada kontrak terikat. Beri notis 60 hari. Tempahan yang sudah disahkan diteruskan sebelum serahan, dan tiada tempahan baru selepas notis."),
         ("Boleh saya duduk di unit sendiri sekali sekala?", "Boleh. Beritahu kami lebih awal dan kami tutup tarikh itu."),
         ("Bagaimana pendapatan dikira?", "Penyata setiap bulan: pendapatan tempahan tolak yuran platform dan kos, dibahagi ikut perjanjian."),
         ("Perlukah saya beli perabot daripada anda?", "Tidak, pilihan anda. Anda boleh tempah sendiri, atau kami belikan untuk anda dan lampirkan setiap resit, jadi anda tahu harga setiap barang."),
         ("Saya ada unit di KL48. Boleh anda urus?", "Boleh. Kami kini terima sebilangan kecil unit KL48. WhatsApp kami untuk lawatan percuma dan anggaran jujur."),
         ("Perlukah renovasi besar?", "Tidak. Kami kekalkan renovasi ringan dan belanja pada hiasan, ikut gaya dan bajet anda. Jika tukar ke sewa jangka panjang nanti, unit sedia."),
         ("Bagaimana kawal bil elektrik?", "Setiap aircond diservis setiap 6 hingga 8 bulan mengikut jadual, dengan rekod setiap unit. Aircond bersih guna kurang elektrik dan jarang rosak, jadi bil TNB terkawal dan tetamu tak mengadu."),
         ("Jika unit rosak?", "Kami periksa unit selepas setiap penginapan, tuntut daripada tetamu dan AirCover for Hosts Airbnb, dan atur pembaikan."),
         ("Jika pengurusan bangunan larang sewa pendek?", "Jika JMB/MC melarang sewa pendek, mana mana pihak boleh tamatkan perjanjian tanpa penalti.")],
    cta_h="Ingin tahu potensi pendapatan unit Trion anda?", cta_p="WhatsApp kami. Kami lihat unit anda dan beri anggaran jujur, percuma.",
    guest_h="Mahu menginap di Trion?", guest_p="Tetamu boleh tempah unit kami di Airbnb, atau WhatsApp kami untuk penginapan lebih lama.",
    foot="MN Living Management Services (SSM 202603033891). Pengurusan sewa pendek di Trion @ KL dan KL48, Jalan Sungai Besi, Chan Sow Lin, 55200 Kuala Lumpur.",
    fine="Jaminan dan perkongsian keuntungan mengikut perjanjian yang ditandatangani.",
    wa_text="Hai MN Living, saya pemilik unit di Trion dan ingin anggaran.",
),
}

CSS = """
:root{--ink:#26221f;--grey:#6f6760;--acc:#9a7b56;--dark:#1f2a2e;--soft:#f5f0e9;--line:#ddd3c6;--bg:#fffdf9}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Inter","Noto Sans SC","Microsoft YaHei",system-ui,sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;font-size:16px}
a{color:inherit}img{max-width:100%;display:block}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;z-index:10;background:rgba(255,253,249,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;height:60px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:700;letter-spacing:.02em}
.brand img{width:40px;height:40px;border-radius:8px}
nav.main{display:flex;gap:18px;font-size:14px}nav.main a{text-decoration:none;color:var(--grey)}nav.main a:hover{color:var(--ink)}
.langs{display:flex;gap:8px;font-size:13px}.langs a{text-decoration:none;color:var(--grey);padding:2px 6px;border-radius:6px}.langs a.on{background:var(--dark);color:#fff}
.hero{position:relative;min-height:78vh;display:flex;align-items:flex-end;color:#fff;background:#222 center/cover no-repeat}
.hero::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 20%,rgba(0,0,0,.72))}
.hero .wrap{position:relative;padding-bottom:64px;padding-top:120px}
.eyebrow{font-size:12px;letter-spacing:.18em;color:#e9dcc8;font-weight:600}
h1{font-size:clamp(30px,5vw,50px);line-height:1.15;margin:.3em 0 .4em;max-width:820px}
.sub{font-size:clamp(16px,2vw,19px);max-width:680px;color:#f3ece2}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:13px 22px;border-radius:999px;font-weight:600;text-decoration:none}
.btn.wa{background:#25d366;color:#08331a}.btn.ghost{border:1.5px solid rgba(255,255,255,.75);color:#fff}
.stats{display:grid;grid-template-columns:repeat(5,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin:-46px auto 0;position:relative;z-index:2;max-width:1040px}
.stats div{background:#fff;padding:18px 12px;text-align:center}.stats b{display:block;font-size:26px;color:var(--dark)}.stats span{font-size:13px;color:var(--grey)}
.asof{text-align:center;font-size:12px;color:var(--grey);margin-top:8px}
section{padding:72px 0}section.soft{background:var(--soft)}
h2{font-size:clamp(24px,3.4vw,34px);line-height:1.25;margin:0 0 28px}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.lead{color:var(--grey);max-width:720px;margin:-14px 0 24px}.cards.c3{grid-template-columns:repeat(3,1fr)}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px}.card h3{margin:0 0 8px;font-size:18px}.card p{margin:0;color:var(--grey);font-size:15px}
.num{display:inline-grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--dark);color:#fff;font-weight:700;margin-bottom:10px}
table.w{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
table.w th{background:var(--dark);color:#fff;text-align:left;padding:12px 16px;font-size:14px}
table.w td{padding:14px 16px;border-top:1px solid var(--line);vertical-align:top}table.w td:first-child{color:var(--grey);width:42%}
.about{display:grid;grid-template-columns:1.1fr 1fr;gap:36px;align-items:center}.about img{border-radius:16px;aspect-ratio:4/3;object-fit:cover}
.guar{background:var(--dark);color:#fff;border-radius:18px;padding:36px;display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.guar.kl{background:var(--acc)}.guar.kl p{color:#fff7ea}#kl48{padding:40px 0 0}
.guar h2{margin:0 0 8px}.guar p{margin:0;max-width:620px;color:#d9d2c8}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.grid figure{margin:0}.grid img{border-radius:12px;aspect-ratio:3/2;object-fit:cover;width:100%;height:auto}
.grid figcaption{font-size:14px;color:var(--grey);margin-top:6px}
.revs{columns:2;column-gap:16px}.revs img{width:100%;border:1px solid var(--line);border-radius:12px;margin-bottom:16px;break-inside:avoid;background:#fff}
.note{font-size:13px;color:var(--grey);margin:-18px 0 22px}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin-bottom:10px}
summary{font-weight:600;cursor:pointer}details p{color:var(--grey);margin:10px 0 0}
.cta{text-align:center}.cta p{color:var(--grey);max-width:560px;margin:0 auto 22px}
.cta .btn.wa{font-size:17px}.alt{display:block;margin-top:12px;color:var(--grey);font-size:14px}
footer{background:var(--dark);color:#cfc8be;font-size:14px;padding:36px 0}footer a{color:#fff}
footer .row{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap}
.fab{position:fixed;right:18px;bottom:18px;z-index:20;background:#25d366;color:#08331a;border-radius:999px;padding:12px 18px;font-weight:700;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.2)}
.art{max-width:760px;margin:0 auto;padding:48px 20px 24px}.art h1{font-size:clamp(28px,4.2vw,40px);color:var(--ink)}
.art .lead{font-size:18px;color:var(--grey);margin:0 0 24px;max-width:none}.art h2{font-size:24px;margin:34px 0 12px}
.art p,.art li{font-size:17px}.art ul{padding-left:22px}.art li{margin:6px 0}.art a{color:var(--acc)}
.crumb{font-size:13px;color:var(--grey)}.crumb a{color:var(--grey)}.upd{font-size:13px;color:var(--grey)}
.ctabox{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:22px;margin:34px 0}
.glist{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}.glist a{text-decoration:none}.glist .card:hover{border-color:var(--acc)}
@media(max-width:860px){.glist{grid-template-columns:1fr}}
@media(max-width:860px){.cards.c3{grid-template-columns:1fr}nav.main{display:none}.stats{grid-template-columns:repeat(3,1fr);margin:-36px 16px 0}.cards{grid-template-columns:1fr 1fr}.about{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.cards{grid-template-columns:1fr}.revs{columns:1}.stats b{font-size:21px}table.w td:first-child{width:45%}section{padding:56px 0}}
"""


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def img_out(src, name, w):
    dst = OUT / "img" / name
    if not dst.exists():
        im = Image.open(src).convert("RGB")
        if im.width > w:
            im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        im.save(dst, "JPEG", quality=80, optimize=True, progressive=True)
    return "/img/" + name


def wa(num, text):
    from urllib.parse import quote
    return f"https://wa.me/{num}?text={quote(text)}"


def page(t):
    L = t["lang"]
    li = {"zh": 1, "en": 2, "ms": 3}[L]
    hero = img_out(HERO, "hero.jpg", 1800)
    about = img_out(ABOUT, "about.jpg", 1100)
    tiles = [(img_out(p, f"unit-{i+1}.jpg", 900), tl[li]) for i, (p, *_), tl in zip(range(99), TILES, TILES)]
    revs = [img_out(RV / f"{r}.png", f"review-{r.split('_')[1]}.jpg", 900) for r in REVIEWS]
    alts = {"en": "Airbnb guest review for MN Living at Trion KL", "zh": "MN Living Trion 住客 Airbnb 评价", "ms": "Ulasan tetamu Airbnb untuk MN Living di Trion KL"}[L]
    url = DOMAIN + t["path"]
    wa1 = wa(WA1, t["wa_text"])
    ld = [{
        "@context": "https://schema.org", "@type": "ProfessionalService", "@id": DOMAIN + "/#org",
        "name": "MN Living", "alternateName": ["MN Living KL", "MN Living Trion", "MN Living Management Services"], "legalName": "MN Living Management Services", "url": DOMAIN + "/",
        "logo": DOMAIN + "/img/logo.png", "image": DOMAIN + hero,
        "description": T["en"]["desc"], "telephone": "+" + WA1, "email": EMAIL,
        "areaServed": [{"@type": "Place", "name": "KL48, Jalan Sungai Besi, Kuala Lumpur"}, {"@type": "Place", "name": "Trion @ KL, Jalan Sungai Besi, Chan Sow Lin, Kuala Lumpur",
                        "address": {"@type": "PostalAddress", "streetAddress": "Jalan Sungai Besi", "addressLocality": "Kuala Lumpur",
                                    "postalCode": "55200", "addressRegion": "Wilayah Persekutuan Kuala Lumpur", "addressCountry": "MY"}}],
        "knowsAbout": ["Airbnb management", "short-term rental management", "Trion @ KL", "KL48", "Superhost"],
        "sameAs": SAME_AS},
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": t["htmllang"],
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
    alt_links = "".join(f'<link rel="alternate" hreflang="{T[k]["htmllang"]}" href="{DOMAIN + T[k]["path"]}">' for k in T)
    alt_links += f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">'
    langs = "".join(f'<a href="{T[k]["path"]}" class="{"on" if k == L else ""}" hreflang="{T[k]["htmllang"]}">{ {"en":"EN","zh":"中文","ms":"BM"}[k] }</a>' for k in ("en", "zh", "ms"))
    nav_ids = ("why", "how", "units", "reviews", "faq")
    nav = "".join(f'<a href="#{i}">{esc(n)}</a>' for i, n in zip(nav_ids, t["nav"]))
    stats = "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in t["stats"])
    why = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["why"])
    setup = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in t["setup"])
    worry = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in t["worry"])
    steps = "".join(f'<div class="card"><div class="num">{i+1}</div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for i, (a, b) in enumerate(t["steps"]))
    grid = "".join(f'<figure><img src="{s}" alt="{esc(c)} Trion KL Airbnb" loading="lazy" width="900" height="600"><figcaption>{esc(c)}</figcaption></figure>' for s, c in tiles)
    rv = "".join(f'<img src="{s}" alt="{alts}" loading="lazy">' for s in revs)
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"])
    return f"""<!doctype html>
<html lang="{t['htmllang']}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<meta name="msvalidate.01" content="816CC01F6110B21CE90168817A535AC2">
<link rel="canonical" href="{url}">{alt_links}
<meta property="og:type" content="website"><meta property="og:site_name" content="MN Living">
<meta property="og:title" content="{esc(t['title'])}"><meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}{hero}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/logo.png"><link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<header><div class="wrap bar"><a class="brand" href="{t['path']}"><img src="/img/logo.png" alt="MN Living logo">MN Living</a>
<nav class="main">{nav}</nav><div class="langs">{langs}</div></div></header>
<main>
<section class="hero" style="background-image:url('{hero}')"><div class="wrap">
<div class="eyebrow">{esc(t['eyebrow'])}</div><h1>{esc(t['h1'])}</h1><p class="sub">{esc(t['sub'])}</p>
<div class="btns"><a class="btn wa" href="{wa1}" rel="nofollow">💬 {esc(t['cta'])}</a><a class="btn ghost" href="#units">{esc(t['cta2'])}</a></div>
</div></section>
<div class="wrap"><div class="stats">{stats}</div><p class="asof">{esc(AS_OF[L])} · Airbnb</p></div>
<section id="kl48"><div class="wrap"><div class="guar kl"><div><h2>{esc(t['kl_h'])}</h2><p>{esc(t['kl_p'])}</p></div><a class="btn wa" href="{wa(WA1, t['wa_text'].replace('Trion', 'KL48'))}" rel="nofollow">💬 WhatsApp</a></div></div></section>
<section id="why"><div class="wrap"><h2>{esc(t['why_h'])}</h2><div class="cards">{why}</div></div></section>
<section id="setup" class="soft"><div class="wrap"><h2>{esc(t['setup_h'])}</h2><p class="lead">{esc(t['setup_p'])}</p><div class="cards c3">{setup}</div></div></section>
<section><div class="wrap about"><div><h2>{esc(t['worry_h'])}</h2>
<table class="w"><thead><tr><th>{esc(t['worry_c'][0])}</th><th>{esc(t['worry_c'][1])}</th></tr></thead><tbody>{worry}</tbody></table></div>
<img src="{about}" alt="Trion KL Airbnb unit by MN Living" loading="lazy"></div></section>
<section id="how"><div class="wrap"><h2>{esc(t['how_h'])}</h2><div class="cards">{steps}</div>
<div class="guar" style="margin-top:28px"><div><h2>{esc(t['g_h'])}</h2><p>{esc(t['g_p'])}</p></div><a class="btn wa" href="{wa1}" rel="nofollow">💬 WhatsApp</a></div></div></section>
<section id="units" class="soft"><div class="wrap"><h2>{esc(t['units_h'])}</h2><div class="grid">{grid}</div></div></section>
<section id="reviews"><div class="wrap"><h2>{esc(t['rev_h'])}</h2><p class="note">{esc(t['rev_note'])}</p><div class="revs">{rv}</div></div></section>
<section id="guides"><div class="wrap"><h2>{esc(GUIDES_H[L])}</h2><div class="glist">{guide_cards(L)}</div></div></section>
<section id="faq" class="soft"><div class="wrap"><h2>{esc(t['faq_h'])}</h2>{faq}</div></section>
<section class="cta"><div class="wrap"><h2>{esc(t['cta_h'])}</h2><p>{esc(t['cta_p'])}</p>
<a class="btn wa" href="{wa1}" rel="nofollow">💬 WhatsApp +60 17 483 8187</a>
<a class="alt" href="https://wa.me/{WA2}" rel="nofollow">WhatsApp +60 11 1553 3366</a>
<p style="margin-top:34px"><b>{esc(t['guest_h'])}</b> {esc(t['guest_p'])}</p></div></section>
</main>
<footer><div class="wrap row"><div><b style="color:#fff">MN Living</b><br>{esc(t['foot'])}<br><small>{esc(t['fine'])}</small></div>
<div>WhatsApp <a href="https://wa.me/{WA1}">+60 17 483 8187</a> · <a href="https://wa.me/{WA2}">+60 11 1553 3366</a><br>
<a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{guides_path(L)}">{esc(GUIDES_H[L])}</a> · <a href="{SAME_AS[0]}">Facebook</a> · <a href="{SAME_AS[1]}">Instagram</a> · <a href="{SAME_AS[2]}">YouTube</a></div></div></footer>
<a class="fab" href="{wa1}" rel="nofollow">💬 WhatsApp</a>
</body></html>"""


INDEXNOW_KEY = "3f9c1e7a5b2d4c6e8a0b1d2f4e6a8c0b"
GUIDES_H = {"en": "Guides for owners and guests", "zh": "屋主和住客指南", "ms": "Panduan untuk pemilik dan tetamu"}
READ = {"en": "Read", "zh": "阅读", "ms": "Baca"}
HOME = {"en": "Home", "zh": "首页", "ms": "Utama"}
UPD = {"en": "Updated", "zh": "更新", "ms": "Dikemas kini"}
CTA = {"en": ("Own a unit at Trion or KL48?", "WhatsApp us for a free viewing and an honest estimate.", "Hi MN Living, I read your guide and would like an estimate for my unit."),
       "zh": ("在 Trion 或 KL48 有单位？", "WhatsApp 我们免费看房、诚实估算。", "Hi MN Living，我看了你们的文章，想估算一下我的单位。"),
       "ms": ("Ada unit di Trion atau KL48?", "WhatsApp kami untuk lawatan percuma dan anggaran jujur.", "Hi MN Living, saya baca panduan anda dan mahu anggaran untuk unit saya.")}


def guides_path(L):
    return {"en": "/guides/", "zh": "/zh/guides/", "ms": "/ms/panduan/"}[L]


def art_path(a):
    return guides_path(a["lang"]) + a["slug"] + "/"


def guide_cards(L):
    return "".join(f'<a href="{art_path(a)}"><div class="card"><h3>{esc(a["h1"])}</h3><p>{esc(a["desc"])}</p></div></a>'
                   for a in ARTICLES if a["lang"] == L)


def inline(text):
    return re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r'<a href="\2">\1</a>', esc(text))


def shell(L, title, desc, url, body, ld, alts=None):
    langs = "".join(f'<a href="{T[k]["path"]}" class="{"on" if k == L else ""}">{ {"en":"EN","zh":"中文","ms":"BM"}[k] }</a>' for k in ("en", "zh", "ms"))
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in (alts or []))
    wa1 = wa(WA1, CTA[L][2])
    return f"""<!doctype html>
<html lang="{T[L]['htmllang']}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="article"><meta property="og:site_name" content="MN Living">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/img/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/logo.png"><link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body>
<header><div class="wrap bar"><a class="brand" href="{T[L]['path']}"><img src="/img/logo.png" alt="MN Living logo">MN Living</a>
<nav class="main"><a href="{T[L]['path']}">{HOME[L]}</a><a href="{guides_path(L)}">{esc(GUIDES_H[L])}</a></nav><div class="langs">{langs}</div></div></header>
<main>{body}
<div class="art" style="padding-top:0"><div class="ctabox"><b>{esc(CTA[L][0])}</b> {esc(CTA[L][1])}<div class="btns" style="margin-top:14px"><a class="btn wa" href="{wa1}" rel="nofollow">💬 WhatsApp +60 17 483 8187</a></div></div></div>
</main>
<footer><div class="wrap row"><div><b style="color:#fff">MN Living</b><br>{esc(T[L]['foot'])}</div>
<div><a href="{T[L]['path']}">{HOME[L]}</a> · <a href="{guides_path(L)}">{esc(GUIDES_H[L])}</a><br>
WhatsApp <a href="https://wa.me/{WA1}">+60 17 483 8187</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>
<a href="{SAME_AS[0]}">Facebook</a> · <a href="{SAME_AS[1]}">Instagram</a> · <a href="{SAME_AS[2]}">YouTube</a></div></div></footer>
<a class="fab" href="{wa1}" rel="nofollow">💬 WhatsApp</a>
</body></html>"""


def article_page(a):
    L, url = a["lang"], DOMAIN + art_path(a)
    out = []
    for b in a["blocks"]:
        if b[0] == "h2":
            out.append(f"<h2>{esc(b[1])}</h2>")
        elif b[0] == "p":
            out.append(f"<p>{inline(b[1])}</p>")
        elif b[0] == "ul":
            out.append("<ul>" + "".join(f"<li>{inline(i)}</li>" for i in b[1]) + "</ul>")
    faq = a.get("faq") or []
    if faq:
        out.append({"en": "<h2>Questions</h2>", "zh": "<h2>常见问题</h2>", "ms": "<h2>Soalan</h2>"}[L])
        out += [f"<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>" for q, x in faq]
    related = [r for r in ARTICLES if r["lang"] == L and r["slug"] != a["slug"]][:3]
    if related:
        out.append(f"<h2>{ {'en': 'More guides', 'zh': '更多文章', 'ms': 'Panduan lain'}[L] }</h2><ul>" +
                   "".join(f'<li><a href="{art_path(r)}">{esc(r["h1"])}</a></li>' for r in related) + "</ul>")
    body = (f'<article class="art"><p class="crumb"><a href="{T[L]["path"]}">{HOME[L]}</a> › <a href="{guides_path(L)}">{esc(GUIDES_H[L])}</a></p>'
            f'<h1>{esc(a["h1"])}</h1><p class="upd">{UPD[L]} {UPDATED} · MN Living</p><p class="lead">{esc(a["lead"])}</p>{"".join(out)}</article>')
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["h1"], "description": a["desc"],
           "inLanguage": T[L]["htmllang"], "datePublished": UPDATED, "dateModified": UPDATED, "mainEntityOfPage": url,
           "image": DOMAIN + "/img/hero.jpg",
           "author": {"@type": "Organization", "name": "MN Living", "url": DOMAIN + "/"},
           "publisher": {"@type": "Organization", "@id": DOMAIN + "/#org", "name": "MN Living", "logo": {"@type": "ImageObject", "url": DOMAIN + "/img/logo.png"}}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": HOME[L], "item": DOMAIN + T[L]["path"]},
              {"@type": "ListItem", "position": 2, "name": GUIDES_H[L], "item": DOMAIN + guides_path(L)},
              {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": T[L]["htmllang"],
                   "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in faq]})
    return shell(L, a["title"], a["desc"], url, body, ld)


def guides_index(L):
    url = DOMAIN + guides_path(L)
    title = {"en": "Airbnb Management Guides for Trion KL & KL48 | MN Living",
             "zh": "Trion KL 和 KL48 Airbnb 托管指南 | MN Living",
             "ms": "Panduan Pengurusan Airbnb Trion KL & KL48 | MN Living"}[L]
    desc = {"en": "Guides from MN Living, a Superhost Airbnb operator at Trion @ KL: management, co-hosting, choosing an operator, real Trion numbers and a guest guide.",
            "zh": "MN Living 的 Airbnb 托管文章：Trion 托管、怎么选托管公司、KL48。",
            "ms": "Panduan MN Living tentang pengurusan Airbnb di Trion @ KL dan KL48."}[L]
    body = f'<div class="art" style="max-width:1000px"><h1>{esc(GUIDES_H[L])}</h1><p class="lead">{esc(desc)}</p><div class="glist">{guide_cards(L)}</div></div>'
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": url, "inLanguage": T[L]["htmllang"],
          "hasPart": [{"@type": "Article", "headline": a["h1"], "url": DOMAIN + art_path(a)} for a in ARTICLES if a["lang"] == L]}
    return shell(L, title, desc, url, body, ld)


def main():
    if OUT.exists():
        for p in OUT.iterdir():
            if p.name != ".git":
                shutil.rmtree(p) if p.is_dir() else p.unlink()
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    lg = Image.open(LOGO).convert("RGB").crop((150, 205, 495, 520)).resize((256, 233), Image.LANCZOS)
    sq = Image.new("RGB", (256, 256), (253, 249, 236)); sq.paste(lg, (0, 12)); sq.save(OUT / "img/logo.png")
    (OUT / "style.css").write_text(CSS.strip(), encoding="utf-8")
    for k, t in T.items():
        d = OUT / t["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(t), encoding="utf-8")
    for L in T:
        d = OUT / guides_path(L).strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(guides_index(L), encoding="utf-8")
    for a in ARTICLES:
        d = OUT / art_path(a).strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(article_page(a), encoding="utf-8")
    (OUT / "CNAME").write_text("mnliving.my\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    # search engines AND AI answer engines are welcome to read everything (Vincent 2/12/2026: SEO + AIEO)
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
            "PerplexityBot", "Google-Extended", "Applebot", "DuckDuckBot"]
    robots = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + "User-agent: *\nAllow: /\n\n"
    (OUT / "robots.txt").write_text(robots + f"Sitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    # IndexNow (Bing, Yandex, Seznam...): key file at the root
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    locs = [T[k]["path"] for k in T] + [guides_path(k) for k in T] + [art_path(a) for a in ARTICLES]
    urls = "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in locs)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    e = T["en"]
    llms = [f"# MN Living", "", f"> {e['desc']}", "",
            "MN Living (MN Living Management Services, SSM 202603033891) is a small Airbnb and short stay management team at Trion @ KL, Jalan Sungai Besi, Chan Sow Lin, Kuala Lumpur, Malaysia. From Dec 2026 it also takes KL48 units (next door to Trion).",
            "", "## Key facts", "- Airbnb Superhost", "- 17 Airbnb listings at Trion @ KL, kept to close to 20 by choice so each unit gets attention",
            "- Light setup: decoration over renovation, owner chooses style and budget (mostly budget); unit can switch back to long term rent at any time",
            "- Past 12 months (as of Nov 2026): 89% occupancy, 352 stays, over 90% five star reviews, 0% cancellations",
            "- Own cleaning team and technician on site at Trion every day", "- No long lock in; 60 days notice",
            "- Guaranteed return available for selected 2 bedroom 2 bathroom units", "- Languages: English, Chinese, Malay",
            "", "## Contact", f"- WhatsApp: +{WA1} (https://wa.me/{WA1}), +{WA2}", f"- Email: {EMAIL}",
            f"- Pages: {DOMAIN}/ (English), {DOMAIN}/zh/ (Chinese), {DOMAIN}/ms/ (Malay)", "", "## FAQ"]
    llms += [f"- {q} {a}" for q, a in e["faq"]]
    llms += ["", "## Guides"] + [f"- [{a['h1']}]({DOMAIN}{art_path(a)}): {a['desc']}" for a in ARTICLES]
    (OUT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    # llms-full.txt: every guide in plain text, so AI answer engines can quote us accurately
    full = ["# MN Living: full guides (plain text)", "", f"> {e['desc']}", ""]
    for a in ARTICLES:
        full += [f"## {a['h1']}", f"URL: {DOMAIN}{art_path(a)}", "", a["lead"], ""]
        for b in a["blocks"]:
            txt = re.sub(r"\[([^\]]+)\]\((/[^)]*)\)", r"\1", b[1]) if b[0] in ("h2", "p") else None
            if b[0] == "h2":
                full += [f"### {txt}"]
            elif b[0] == "p":
                full += [txt, ""]
            elif b[0] == "ul":
                full += [f"- {re.sub(r'\[([^\]]+)\]\((/[^)]*)\)', r'\1', i)}" for i in b[1]] + [""]
        for q, x in a.get("faq") or []:
            full += [f"Q: {q}", f"A: {x}", ""]
    (OUT / "llms-full.txt").write_text("\n".join(full) + "\n", encoding="utf-8")
    (OUT / "404.html").write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><a href="/">MN Living</a>', encoding="utf-8")
    print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))


if __name__ == "__main__":
    main()
