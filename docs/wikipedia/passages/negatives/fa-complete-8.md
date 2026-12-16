# fa · complete distractor coverage · page 8

[Review summary](README.md)

### test_query1438 · negative_test_query1438_00000 · PARTIAL

Windows 265926 / 804000 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 14990 passage 9

Shares OS management of per-process virtual address spaces, with distinct isolation and translation mechanics.

Evaluation | Training
---|---
هستهٔ سیستم عامل با قابلیت حافظهٔ مجازی وظیفهٔ تأمین امنیت پروسه‌های اشغال‌شده در مموری را دارد، یعنی باید از دسترسی برنامه‌ها یا پروسه‌ها به منابع و حافظهٔ اشغال‌شده توسط پروسه‌های دیگر جلوگیری کند. به‌طور کلی اگر سیستم عامل قابلیت حافظهٔ مجازی داشته باشد، فضایی برای آدرس‌های پروسه‌ها و برنامه‌های در حال اجرا که آدرس مجازی نامیده می‌شود تا برنامهٔ دیگری نتواند به آن بخش از حافظه دسترسی یابد. هستهٔ سیستم عامل وظیفهٔ مدیریت و گرفتن آدرس‌های مجازی را دارد. | In computing, virtual memory is a memory management technique that is implemented using both hardware and software. It maps memory addresses used by a program, called &quot;virtual addresses&quot;, into &quot;physical addresses&quot; in computer memory. Main storage, as seen by a process or task, appears as a contiguous address space or collection of contiguous segments. The operating system manages virtual address spaces and the assignment of real memory to virtual memory. Address translation hardware in the CPU, often referred to as a memory management unit or &quot;MMU&quot;, automatically translates virtual addresses to physical addresses. Software within the operating system may extend these capabilities to provide a virtual address space that can exceed the capacity of real memory and thus reference more memory than is physically present in the computer.

### test_query1438 · negative_test_query1438_00000 · PARTIAL

Windows 265926 / 1596830 · Qwen rank 2 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 21034 passage 13

Shares kernel management and protection of memory between processes, with broader kernel resources and startup details.

Evaluation | Training
---|---
هستهٔ سیستم عامل با قابلیت حافظهٔ مجازی وظیفهٔ تأمین امنیت پروسه‌های اشغال‌شده در مموری را دارد، یعنی باید از دسترسی برنامه‌ها یا پروسه‌ها به منابع و حافظهٔ اشغال‌شده توسط پروسه‌های دیگر جلوگیری کند. به‌طور کلی اگر سیستم عامل قابلیت حافظهٔ مجازی داشته باشد، فضایی برای آدرس‌های پروسه‌ها و برنامه‌های در حال اجرا که آدرس مجازی نامیده می‌شود تا برنامهٔ دیگری نتواند به آن بخش از حافظه دسترسی یابد. هستهٔ سیستم عامل وظیفهٔ مدیریت و گرفتن آدرس‌های مجازی را دارد. | The kernel is a computer program at the core of a computer&#x27;s operating system and generally has complete control over everything in the system. Kernel is also responsible for preventing and mitigating conflicts between different processes It is the portion of the operating system code that is always resident in memory and facilitates interactions between hardware and software components. A full kernel controls all hardware resources (e.g. I/O, memory, cryptography) via device drivers, arbitrates conflicts between processes concerning such resources, and optimizes the utilization of common resources e.g. CPU &amp; cache usage, file systems, and network sockets. On most systems, the kernel is one of the first programs loaded on startup (after the bootloader). It handles the rest of startup as well as memory, peripherals, and input/output (I/O) requests from software, translating them into data-processing instructions for the central processing unit.

### test_query1438 · negative_test_query1438_00001 · PARTIAL

Windows 265927 / 1013309 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 5282 passage 9

Shares user programs requiring system calls for privileged file reads and writes, with Chinese examples of other services.

Evaluation | Training
---|---
هستهٔ سیستم عامل از هرگونه دسترسی به نوشتن یا خواندن در دیسک جلوگیری می‌کند، بنابرین برای نوشتن فایلی (یا خواندن) تنها راه موجود استفاده از فراخوانی سیستم یا فراخوانی توابع سیستم هست، این به این معنی است تنها با فراخواندن توابعی که در هستهٔ سیستم عامل تعریف شده‌اند می‌توان روی دیسک نوشت یا فایلی را خواند. هرگونه خواندن یا نوشتن فایلی در حلقهٔ ۳ یا فضای کاربری توسط هستهٔ سیستم عامل جلوگیری می‌شود، دسترسی به دیسک تنها در حالت کرنل یا هسته ممکن است. | 的运行分为两个级别： - 用户态：用户态运行的进程可以直接读取用户程序的数据 - 系统态：几乎可以不受限制地访问计算机的任何资源 我们运行的程序基本都是运行在用户态，如果调用系统态级别的功能就需要系统调用。也就是说，凡是与系统态级别的资源有关的操作（如文件管理、进程控制、内存管理等），都必须通过系统调用方式向操作系统提出服务请求，并由操作系统代为完成。 按功能可大致分为如下几类： - 设备管理。完成设备的请求或释放，以及设备启动等功能。 - 文件管理。完成文件的读、写、创建及删除等功能。 - 进程控制。完成进程的创建、撤销、阻塞及唤醒等功能。 - 进程通信。完成进程之间的消息传递或信号传递等功能。 - 内存管理。完成内存的分配、回收以及获取作业占用内存区大小及地址等功能 进程和线程的区别

### test_query1438 · negative_test_query1438_00005 · PARTIAL

Windows 265931 / 1275645 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 1984 passage 2

Shares text and keyboard CLI versus graphical GUI, with distinct OS examples and naming and console details.

Evaluation | Training
---|---
سیستم عامل‌های مدرن از قابلیت رابط کاربری گرافیکی در کنار رابط خط فرمانی پشتیبانی می‌کنند، مانند ویندوز لینوکس، مک او.اس. سیستم عامل‌هایی با پشتیبانی GUI یا رابط کاربری گرافیکی یک دسکتاپ یا میزکار دارند، اما سیستم عامل‌هایی که تنها رابط خط فرمانی یا CLI دارند، در یک ترمینال با یک پوسته اجرا می‌شوند. رابط کاربری در واقع شیوهٔ ارتباط فضای کاربری با سیستم عامل است. در سیستم عامل‌هایی که تنها CLI دارند، شیوهٔ ارتباط با سیستم، تنها به صورت دستورهایی خاص به صورت متنی (تنها راه ورودی کیبورد هست) است و در سیستم عامل‌هایی با قابلیت GUI به صورت گرافیکی و راحت‌تر است. | キャラクタユーザインタフェース コマンドラインインタフェース (command line interface, CLI) またはキャラクタユーザインタフェース (character user interface, CUI)[1]（あるいはキャラクタベースユーザインタフェース (character-based user interface, CUI) [2]、コンソールユーザインタフェース (console user interface, CUI) [3] [4]とも）は、コンピュータにおいて、キーボードを用いて入力を行い文字によって出力を行う様式のユーザインタフェースである。グラフィカルユーザインタフェース (GUI) の対義語として使われる。キャラクタユーザインタフェース (CUI) という呼称は日本でだけ用いられるものであり、他では用いられない[要出典]。 コンソール入出力は標準入出力として、多くのプログラム言語で標準ライブラリや組み込みの言語機能として規格化されている[5]。 特徴[編集]

### test_query144 · negative_test_query144_00001 · PARTIAL

Windows 254182 / 1083237 · Qwen rank 5 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 10639 passage 1

Shares reported infant massage benefits for growth, sleep and relaxation, with separate oil and developmental claims.

Evaluation | Training
---|---
روغن کنجد برای ماساژ نوزاد و نیز برای آرام کردن نوزادان استفاده می‌شود و به سیستم مغز و عصبی آن‌ها کمک می‌کند که به آرامش برسند و بهتر بخوابند. این بیانیه شبیه به دیگر داروهای درمانی می‌باشد، این باور وجود دارد که با وجود آنتی‌اکسیدان روند پیری را کاهش داده و باعث افزایش طول عمر می‌شود. در سال ۲۰۰۰مطالعات پزشکی نشان داده شده که ماساژ نوزادان با روغن کنجد به وزن، طول آن‌ها کمک می‌کند. | culo con sus padres. Pero no sólo los bebés prematuros pueden disfrutar de los fantásticos beneficios que proporcionan los masajes, cualquier bebé es susceptible de recibir un masaje, siempre adaptádolo a sus características y circunstancias. Estos son algunos de los múltiples beneficios que aporta el masaje a los bebés: - Ayuda y mejora el crecimiento y desarrollo. - Estimula el sistema motriz y muscular, desarrollando la coordinación y el equilibrio, aumentando la elasticidad de los tejidos y la circulación sanguínea. - Desarrolla su sistema inmunitario. - Fortalece la autoestima y el afecto. - Aumenta su seguridad, el bebé se siente protegido y cuidado, reforzando el vínculo con sus padres mediante la comunicación afectiva y el amor recíproco. - Favorece la comunicación con el entorno y evita bloqueos a la hora de enfrentarse con nuevas experiencias. - Impulsa sus capacidades cognitivas. - Facilita el sueño. - Ayuda a la relajación.

### test_query1440 · negative_test_query1440_00004 · PARTIAL

Windows 265946 / 1567359 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 16081 passage 12

Shares medication treating hemorrhoids and vascular involvement, with different drug formulations and symptoms.

Evaluation | Training
---|---
شیاف آنتی هموروئید: این دارو معمولاً در درمان هموروئید یا بواسیر نقش دارد اما در مواردی دیگر نیز کاربرد خواهد داشت. هموروئید به اتساع یا همان گشاد شدن عروق در ناحیه مقعد گفته می‌شود که علائمی مانند درد، سوزش، خارش و خونریزی را به همراه دارد. مصرف این چنین پمادها معمولاً در مراحل ابتدایی و برای رفع علائم این بیماری به کار می‌رود. | Preparation H is an American brand of medications that is made by Pfizer, used in the treatment of hemorrhoids. Hemorrhoids are caused at least in part by inflamed blood vessels, and most versions of Preparation H work by reducing inflammation in blood vessels.

### test_query1440 · negative_test_query1440_00004 · PARTIAL

Windows 265946 / 921239 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 283 passage 1

Shares dilated anal vessels and itching, irritation and bleeding, with different treatment and additional medication information.

Evaluation | Training
---|---
شیاف آنتی هموروئید: این دارو معمولاً در درمان هموروئید یا بواسیر نقش دارد اما در مواردی دیگر نیز کاربرد خواهد داشت. هموروئید به اتساع یا همان گشاد شدن عروق در ناحیه مقعد گفته می‌شود که علائمی مانند درد، سوزش، خارش و خونریزی را به همراه دارد. مصرف این چنین پمادها معمولاً در مراحل ابتدایی و برای رفع علائم این بیماری به کار می‌رود. | Sedorrhoide crème rectale Pommade Hemorroides anesthésiante Les problèmes apparaissent lorsque survient une crise hémorroïdaire, causée par une dilatation anormale de ces veines. Ces hémorroïdes dilatées peuvent alors s’extérioriser pour former une sorte de «boule» au niveau de l’anus. Cette crise hémorroïdaire se traduit par une gêne plus ou moins importante. Démangeaison, irritation, et petits saignements pendant ou après les selles (retrouvés sur le papier-toilette ou sur les sous- vêtements) constituent le trio de symptômes habituels des hémorroïdes. Elle n’est généralement utilisée que pour les hémorroïdes internes. Si vous présentez une prise de poids, cela peut être un symptôme associé à l’utilisation d’une trop grande quantité d’ANDROTARDYL. Votre médecin peut décider de vous faire des injections moins souvent. Votre médecin mesurera régulièrement les taux sanguins de testostérone à la fin de l’intervalle entre deux injections pour s’assurer que celui-ci est correct. SEDORRHOIDE CRISE HEMORROIDAIRE, crème rectale –

### test_query1440 · negative_test_query1440_00006 · PARTIAL

Windows 265948 / 1300376 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 7638 passage 5

Shares diclofenac treating arthritis, rheumatic problems, gout, postoperative pain and menstrual pain, with different other indications and contraindications.

Evaluation | Training
---|---
شیاف دیکلوفناک: شیاف دیکلوفناک (Diclofenac) یکی از داروهای ضد التهاب غیر استروئیدی است که معمولاً جهت کنترل درد استفاده می‌شود. دیکلوفناک به عنوان کاهنده درد، تحریک، تورم و خشکی مفصل در آرتریت، نقرس و سایر بیماری‌های روماتیسمی و نیز برای درمان دیگر موارد درد مثل سردرد، درد عضلانی، درد قاعدگی، درد پس از جراحی و زایمان نیز استفاده می‌شود. | Diclofenaco Sódico é indicado para casos de artrite reumatoide; espondilite anquilosante; osteoartrose; reumatismo não articular; condições inflamatórias e/ou dolorosas, pós-traumáticas e pós-operatórias em ginecologia, ortopedia e odontologia; crises agudas de gota; síndromes dolorosas da coluna vertebral; cólicas renal e biliar, faringoamigdalites, otites, anexite,dismenorreia primária e outros processos infecciosos acompanhados de dor. Diclofenaco Sódico está contraindicado para pacientes com reconhecida hipersensibilidade aos componentes da formulação. Não deve ser usado por mulheres grávidas. O uso é também contraindicado para pacientes com história de úlcera péptica; hipertensão arterial; diabetes; insuficiência cardíaca; bloqueio aurículoventricular; bradicardia e infecção micótica sistêmica ou hipersensibilidade a qualquer um dos excipientes.

### test_query1441 · negative_test_query1441_00001 · PARTIAL

Windows 265951 / 1192797 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 10882 passage 15

Shares HPV vaccination in men preventing genital warts and cancers, with distinct risk groups and screening details.

Evaluation | Training
---|---
واکسن گارداسیل در مردان مؤثر است و می‌تواند زگیل تناسلی، سرطان مقعد، آلت و برخی ضایعات پیش سرطانی که توسط انواع خاصی از ویروس پاپیلومای انسانی ایجاد می‌شود محافظت کند. مردانی که با مردان رابطه جنسی داشته باشند بیشتر در معرض بیماری‌های مرتبط با ویروس پاپیلومای انسانی تیپ ۶٬۱۱٬۱۶٬۱۸ و سرطان معقد و آلت تناسلی هستند. | Les essais cliniques et la surveillance après la mise sur le marché montrent que les vaccins anti-PVH sont recherche papillomavirus femme sûrs et très efficaces pour prévenir les infections à PVH. Certains pays ont commencé à vacciner les garçons; en effet, la vaccination prévient les cancers génitaux recherche papillomavirus femme les deux sexes et deux des vaccins disponibles empêchent aussi le développement de condylomes génitaux chez les hommes et les femmes. Même si la vaccination anti-PVH est mise en place dans un pays, il convient de poursuivre le développement et le renforcement des programmes de dépistage. Recherche papillomavirus femme le dépistage met en évidence des lésions précancéreuses, ces dernières peuvent être facilement traitées et le cancer peut ainsi être évité. Papillomavirus : risques et protection - La Maison des maternelles #LMDM Le dépistage peut également détecter un cancer à un stade précoce, ce qui augmente le potentiel de guérison du traitement proposé. Comme les lésions précancéreuses mettent de nombreuses années

### test_query1441 · negative_test_query1441_00002 · PARTIAL

Windows 265952 / 1135776 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 4588 passage 9

Shares the three-dose HPV vaccine schedule and incomplete cancer protection, with different screening and risk advice.

Evaluation | Training
---|---
این واکسن در سه اندازه ۰٫۵ میلی لیتری طی ۶ ماه در عضله تزریق می‌شود. تزریق دوم ۱ ماه یا ۲ ماه پس از اولی، و تزریق سوم ۴ ماه بعد تزریق دوم (صفر، یک (دو)، شش) انجام می‌شود. پس از گذشت سه ماه از اولین روز واکسن اثر واکسن ایجاد شده‌است. این واکسن جایگزین آزمایش پاپ اسمیر از نظر سرطان دهانه رحم در زنان نمی‌شود. گارداسیل از همه انواع سرطان‌های دهانه رحم پیشگیری نمی‌کند و به عنوان درمان سرطان‌های رحم و مقعد کاربرد ندارد. انستیتو ملی سرطان ایالات متحده آمریکا تداوم اثر این واکسن برای تیپ ۱۶ و ۱۸ ویروس را هشت سال اعلام کرده که طولانی‌ترین زمانی است که آزمایش و شواهد علمی وجود دارد. | Para evitar contagiarte, la ginecóloga indica que el uso correcto y constante del condón puede reducir la transmisión de VPH. No obstante, ya que las partes que no están cubiertas por el preservativo pueden infectarse por el virus, este método no elimina todo riesgo contra la transmisión de infecciones. Por tal razón, la especialista recomienda vacunarse contra el virus del VPH, y así disminuir el porciento de riesgo de infectarte. De acuerdo con la experta, las estadísticas demuestran que las vacunas previenen en un 70% la posibilidad de contraer cáncer, y en un 90% el desarrollo de verrugas genitales. “Se recomienda que los preadolescentes, tanto varones como mujeres, se pongan la vacuna del virus de papiloma humano a la edad de 11 o 12 años, de modo que queden protegidos antes de que se expongan al virus”, recalca la doctora Romaguera La ginecóloga explica que la vacuna se administra en tres dosis. La segunda dosis se debe poner uno o dos meses después de la primera y la tercera dosis se debe administrar seis meses después de la primera. Para asegurar la mejor

### test_query1441 · negative_test_query1441_00002 · PARTIAL

Windows 265952 / 1135777 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 4588 passage 9

Shares three injections with the second at one to two months and third at six months, with other clinical details.

Evaluation | Training
---|---
این واکسن در سه اندازه ۰٫۵ میلی لیتری طی ۶ ماه در عضله تزریق می‌شود. تزریق دوم ۱ ماه یا ۲ ماه پس از اولی، و تزریق سوم ۴ ماه بعد تزریق دوم (صفر، یک (دو)، شش) انجام می‌شود. پس از گذشت سه ماه از اولین روز واکسن اثر واکسن ایجاد شده‌است. این واکسن جایگزین آزمایش پاپ اسمیر از نظر سرطان دهانه رحم در زنان نمی‌شود. گارداسیل از همه انواع سرطان‌های دهانه رحم پیشگیری نمی‌کند و به عنوان درمان سرطان‌های رحم و مقعد کاربرد ندارد. انستیتو ملی سرطان ایالات متحده آمریکا تداوم اثر این واکسن برای تیپ ۱۶ و ۱۸ ویروس را هشت سال اعلام کرده که طولانی‌ترین زمانی است که آزمایش و شواهد علمی وجود دارد. | tres dosis. La segunda dosis se debe poner uno o dos meses después de la primera y la tercera dosis se debe administrar seis meses después de la primera. Para asegurar la mejor protección, la especialista recalca la importancia de que se concluya por completo el protocolo de las tres dosis. “Si su adolescente no se ha puesto la vacuna todavía, hable con su médico para que se la ponga lo más pronto posible”, recalcó Romaguera.

### test_query1446 · negative_test_query1446_00002 · PARTIAL

Windows 265996 / 411520 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2457 passage 3

Shares Scheele&#x27;s 1774 discovery and oxygen error and Davy&#x27;s 1810 naming and element recognition, with additional biography.

Evaluation | Training
---|---
کلر (از واژه یونانی χλωρος به معنی سبز) را Carl Wilhelm Scheele در سال ۱۷۷۴ کشف نمود و اشتباهاً تصور کرد این عنصر حاوی اکسیژن است. Humphry Davy در سال ۱۸۱۰ نام کلر را برای این ماده انتخاب کرد و اصرار داشت که این ماده در واقع یک عنصر است. | was discovered in 1774 by Swedish chemist Carl Wilhelm Scheele, who called it &quot;dephlogisticated marine acid&quot; (see phlogiston theory) and mistakenly thought it contained oxygen. Davy showed that the acid of Scheele&#x27;s substance, called at the time oxymuriatic acid, contained no oxygen. This discovery overturned Lavoisier&#x27;s definition of acids as compounds of oxygen. In 1810, chlorine was given its current name by Humphry Davy, who insisted that chlorine was in fact an element. Popular public figure Davy revelled in his public status, as his lectures gathered many spectators. He became well known in 1799 due to his experiments with the physiological action of some gases, including laughing gas (nitrous oxide), with enthusiastic experimental subjects including his poet friends Robert Southey and Samuel Taylor Coleridge. Davy later damaged his eyesight in a laboratory accident with nitrogen trichloride. Pierre Louis Dulong first prepared this compound in 1812, and lost two fingers and an eye in two separate explosions with it. Davy&#x27;s own accident induced him to hire Michael Faraday

### test_query1446 · negative_test_query1446_00002 · PARTIAL

Windows 265996 / 535788 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12548 passage 5

Shares Scheele&#x27;s 1774 characterization and mistaken supposition and Davy&#x27;s 1810 identification, with broader chemistry and history.

Evaluation | Training
---|---
کلر (از واژه یونانی χλωρος به معنی سبز) را Carl Wilhelm Scheele در سال ۱۷۷۴ کشف نمود و اشتباهاً تصور کرد این عنصر حاوی اکسیژن است. Humphry Davy در سال ۱۸۱۰ نام کلر را برای این ماده انتخاب کرد و اصرار داشت که این ماده در واقع یک عنصر است. | Chlorine is a chemical element with symbol Cl and atomic number 17. It has a relative atomic mass of about 35.5. Chlorine is in the halogen group (17) and is the second lightest halogen, following fluorine. The element is a yellow-green diatomic gas under standard conditions. Chlorine has the highest electron affinity and the third highest electronegativity of all the reactive elements. For this reason, chlorine is a strong oxidizing agent. Free chlorine is rare on Earth, and is usually a result of direct or indirect oxidation by oxygen. The most common compound of chlorine, sodium chloride (common salt), has been known since ancient times. Around 1630, chlorine gas was first synthesized in a chemical reaction, but not recognized as a fundamentally important substance. Carl Wilhelm Scheele wrote a description of chlorine gas in 1774, supposing it to be an oxide of a new element. In 1809, chemists suggested that the gas might be a pure element, and this was confirmed by Sir Humphry Davy in 1810, who named it from . Nearly all chlorine in the Earth&#x27;s crust is in the form of ionic

### test_query1446 · negative_test_query1446_00002 · PARTIAL

Windows 265996 / 535789 · Qwen rank 4 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12548 passage 5

Shares Davy recognizing chlorine as an element and naming it in 1810, with distinct Scheele and natural occurrence details.

Evaluation | Training
---|---
کلر (از واژه یونانی χλωρος به معنی سبز) را Carl Wilhelm Scheele در سال ۱۷۷۴ کشف نمود و اشتباهاً تصور کرد این عنصر حاوی اکسیژن است. Humphry Davy در سال ۱۸۱۰ نام کلر را برای این ماده انتخاب کرد و اصرار داشت که این ماده در واقع یک عنصر است. | ted that the gas might be a pure element, and this was confirmed by Sir Humphry Davy in 1810, who named it from . Nearly all chlorine in the Earth&#x27;s crust is in the form of ionic chloride compounds, which includes table salt. It is the

### test_query1446 · negative_test_query1446_00003 · PARTIAL

Windows 265997 / 535809 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12548 passage 15

Shares chlorine production by electrolysis of aqueous sodium chloride, with separate sources, process history and coproducts.

Evaluation | Training
---|---
به‌وسیله برقکافت محلول آبداری از کلرید سدیم، کلر تولید می‌شود. این عنصر در طبیعت فقط به صورت ترکیب با سایر عناصر و عمدتاً سدیم به شکل نمک طعام (NaCl)، و همچنین در کارنالیت و سیلویت، یافت می‌شود. | ithout a purpose. Production In industry, elemental chlorine is usually produced by the electrolysis of sodium chloride dissolved in water. This method, the chloralkali process industrialized in 1892, now provides most industrial chlorine gas. Along with chlorine, the method yields hydrogen gas and sodium hydroxide, which is the most valuable product. The process proceeds according to the following chemical equation: 2 NaCl + 2 H2O → Cl2 + H2 + 2 NaOH The electrolysis of chloride solutions all proceed

### test_query1446 · negative_test_query1446_00003 · PARTIAL

Windows 265997 / 535794 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12548 passage 8

Shares chlorine from brine electrolysis and chloride occurrence including table salt, with extensive additional applications.

Evaluation | Training
---|---
به‌وسیله برقکافت محلول آبداری از کلرید سدیم، کلر تولید می‌شود. این عنصر در طبیعت فقط به صورت ترکیب با سایر عناصر و عمدتاً سدیم به شکل نمک طعام (NaCl)، و همچنین در کارنالیت و سیلویت، یافت می‌شود. | pure element, and this was confirmed by Sir Humphry Davy in 1810, who named it from . Nearly all chlorine in the Earth&#x27;s crust is in the form of ionic chloride compounds, which includes table salt. It is the second most abundant halogen and 21st most abundant chemical element in Earth&#x27;s crust. Elemental chlorine is commercially produced from brine by electrolysis. The high oxidizing potential of elemental chlorine led to the development of commercial bleaches and disinfectants, and a reagent for many processes in the chemical industry. Chlorine is used in the manufacture of a wide range of consumer products, about two-thirds of them organic chemicals such as polyvinyl chloride, and many intermediates for production of plastics and other end products which do not contain the element. As a common disinfectant, elemental chlorine and chlorine-generating compounds are used more directly in swimming pools to keep them clean and sanitary. In the form of chloride ions, chlorine is necessary to all known species of life. Other types of chlorine compounds are rare in living organisms, and

### test_query1446 · negative_test_query1446_00004 · PARTIAL

Windows 265998 / 535793 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12548 passage 7

Shares chlorine&#x27;s two stable isotopes and their exact percentages and weighted mass, with different ancillary isotope and chemistry history.

Evaluation | Training
---|---
دو ایزوتوپ پایدار اصلی برای کلر با جرم ۳۵ و۳۷ وجود دارد که به نسبت‌های به ترتیب ۳:۱ یافت شده و وزن اتمی مقادیر عمده و مشهود ۵/۳۵ را در اتم‌های کلر ایجاد می‌کنند. کلر دارای ۹ ایزوتوپ با جرم اتمی بین ۳۲ و ۴۰ است که تنها سه عدد از این ایزوتوپ‌ها به صورت طبیعی یافت می‌شوند. کلر پایدار ۳۵ (۷۷/۷۵٪)، کلر ۳۷(۲۳/۲۴٪) و کلر رادیواکتیو ۳۶. | an 2000 naturally occurring organic chlorine compounds are known. Isotopes Chlorine has a wide range of isotopes. The two stable isotopes are 35Cl (75.77%) and 37Cl (24.23%). Together they give chlorine a relative atomic mass of 35.4527 g/mol. The half-integer value for chlorine&#x27;s weight caused some confusion in the early days of chemistry, when chemists were working on the postulate that atoms were composed of units of hydrogen (see Proust&#x27;s law) and

### test_query1446 · negative_test_query1446_00004 · PARTIAL

Windows 265998 / 579560 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15482 passage 14

Shares chlorine&#x27;s average mass and contributions of 35 and 37 isotopes, with distinct general and radioactive isotope details.

Evaluation | Training
---|---
دو ایزوتوپ پایدار اصلی برای کلر با جرم ۳۵ و۳۷ وجود دارد که به نسبت‌های به ترتیب ۳:۱ یافت شده و وزن اتمی مقادیر عمده و مشهود ۵/۳۵ را در اتم‌های کلر ایجاد می‌کنند. کلر دارای ۹ ایزوتوپ با جرم اتمی بین ۳۲ و ۴۰ است که تنها سه عدد از این ایزوتوپ‌ها به صورت طبیعی یافت می‌شوند. کلر پایدار ۳۵ (۷۷/۷۵٪)، کلر ۳۷(۲۳/۲۴٪) و کلر رادیواکتیو ۳۶. | omic masses of all the chemical element&#x27;s isotopes as found in a particular environment, weighted by isotopic abundance, relative to the atomic mass unit (u). This number may be a fraction that is not close to a whole number, due to the averaging process. For example, the relative atomic mass of chlorine is 35.453 u, which differs greatly from a whole number due to being made of an average of 76% chlorine-35 and 24% chlorine-37. Whenever a

### test_query1446 · negative_test_query1446_00004 · PARTIAL

Windows 265998 / 416026 · Qwen rank 4 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2655 passage 12

Shares chlorine-35 and chlorine-37 with roughly 76-to-24 abundance and atomic mass near 35.5, with distinct extra isotopes and general chemistry.

Evaluation | Training
---|---
دو ایزوتوپ پایدار اصلی برای کلر با جرم ۳۵ و۳۷ وجود دارد که به نسبت‌های به ترتیب ۳:۱ یافت شده و وزن اتمی مقادیر عمده و مشهود ۵/۳۵ را در اتم‌های کلر ایجاد می‌کنند. کلر دارای ۹ ایزوتوپ با جرم اتمی بین ۳۲ و ۴۰ است که تنها سه عدد از این ایزوتوپ‌ها به صورت طبیعی یافت می‌شوند. کلر پایدار ۳۵ (۷۷/۷۵٪)، کلر ۳۷(۲۳/۲۴٪) و کلر رادیواکتیو ۳۶. | to the averaging process. For example, the relative atomic mass of chlorine is 35.453 u, which differs greatly from a whole number due to being made of an average of 76% chlorine-35 and 24% chlorine-37. Whenever a relative atomic mass value differs by more than 1% from a whole number, it is due to this averaging effect resulting from significant amounts of more than one isotope being naturally present in the sample of the element in question. Chemically pure and isotopically pure Chemists and nuclear scientists have different definitions of a pure element. In chemistry, a pure element means a substance whose atoms all (or in practice almost all) have the same atomic number, or number of protons. Nuclear scientists, however, define a pure element as one that consists of only one stable isotope. For example, a copper wire is 99.99% chemically pure if 99.99% of its atoms are copper, with 29 protons each. However it is not isotopically pure since ordinary copper consists of two stable isotopes, 69% 63Cu and 31% 65Cu, with different numbers of neutrons. However, a pure gold ingot

### test_query1449 · negative_test_query1449_00000 · PARTIAL

Windows 266028 / 1527209 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 9979 passage 13

Shares Middle Persian origin meaning given by God, with Persian Avestan attestations and English comparative roots.

Evaluation | Training
---|---
بَغداد واژه‌ای است به زبان پهلوی (پارسی میانه) به معنای خُداداده. این واژه پیش از اینکه بر این شهر گذارده شود در اوستا به گونهٔ صفت آورده شده بود. این واژه در اوستا به ریخت بغوداته bağō-dâta و به همان معنا در بخش‌هایی از اوستا از آن دسته وندیداد آورده شده‌است. در پارسی میانه این واژه باز به همان معنا و اینبار به ریخت بَغ‌دات آورده شده‌است. | Arab authors, realizing the pre-Islamic origins of Baghdad&#x27;s name, generally looked for its roots in Middle Persian. They suggested various meanings, the most common of which was &quot;bestowed by God&quot;. Modern scholars generally tend to favor this etymology, which views the word as a Persian compound of bagh () &quot;god&quot; and dād () &quot;given&quot;. In Old Persian the first element can be traced to boghu and is related to Indo-Iranian bhag and Slavic bog &quot;god.&quot; A similar term in Middle Persian is the name Mithradāt (Mehrdad in New Persian), known in English by its borrowed Hellenistic form Mithridates, meaning &quot;Given by Mithra&quot; (dāt is the more archaic form of dād, related to Sanskrit dāt, Latin dat and English donor), ultimately borrowed from Persian Mehrdad. There are a number of other locations whose names are compounds of the Middle Persian word bagh, including Baghlan and Bagram in Afghanistan, Baghshan in Iran itself, and Baghdati in Georgia, which likely share the same etymological Iranic origins.

### test_query1449 · negative_test_query1449_00001 · PARTIAL

Windows 266029 / 1527209 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 9979 passage 13

Shares the element bagh meaning god and Mehrdad as similar compound, with different other examples and place names.

Evaluation | Training
---|---
نام‌های دیگری نیز با همین شکل ساخته شده‌است مانند خداداد، مهرداد، تیرداد، یا الله داد، محمد داد، علی داد و «بغ» یعنی خدا چنان‌که به پادشاهان چین «بغ پور» و به شکل معرب آن فغفور می‌گفته‌اند؛ و نام‌های دو مکان «بجستان» و «بیستون» نیز هردو دگریدهٔ «بغستان» است. | Arab authors, realizing the pre-Islamic origins of Baghdad&#x27;s name, generally looked for its roots in Middle Persian. They suggested various meanings, the most common of which was &quot;bestowed by God&quot;. Modern scholars generally tend to favor this etymology, which views the word as a Persian compound of bagh () &quot;god&quot; and dād () &quot;given&quot;. In Old Persian the first element can be traced to boghu and is related to Indo-Iranian bhag and Slavic bog &quot;god.&quot; A similar term in Middle Persian is the name Mithradāt (Mehrdad in New Persian), known in English by its borrowed Hellenistic form Mithridates, meaning &quot;Given by Mithra&quot; (dāt is the more archaic form of dād, related to Sanskrit dāt, Latin dat and English donor), ultimately borrowed from Persian Mehrdad. There are a number of other locations whose names are compounds of the Middle Persian word bagh, including Baghlan and Bagram in Afghanistan, Baghshan in Iran itself, and Baghdati in Georgia, which likely share the same etymological Iranic origins.

### test_query1449 · negative_test_query1449_00003 · PARTIAL

Windows 266031 / 1527209 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 9979 passage 13

Shares favored etymology of Baghdad combining Persian god and given, with different comparative etymology details.

Evaluation | Training
---|---
اگرچه دربارهٔ ریشه‌های ایرانی هیچ شبهه‌ای وجود ندارد، واژهٔ بغداد دو نوع ریشهٔ اصلی گوناگون داشته‌است. قابل اطمینان‌ترین موردی که توافق بیشتری بر روی آن گردیده، لفظی است که از ترکیب پارسی باستان با نام «باگا» (=بت، خدا) +داتا (=معلوم مسلم) به وجود آمده که واژهٔ پارسی میانهٔ «بگدات / بگداد» (= داده شده توسط خداوند) از آن گرفته شده؛ و سرانجام به واژهٔ فارسی امروزی و عربی «بغداد» تغییر یافته‌است. | Arab authors, realizing the pre-Islamic origins of Baghdad&#x27;s name, generally looked for its roots in Middle Persian. They suggested various meanings, the most common of which was &quot;bestowed by God&quot;. Modern scholars generally tend to favor this etymology, which views the word as a Persian compound of bagh () &quot;god&quot; and dād () &quot;given&quot;. In Old Persian the first element can be traced to boghu and is related to Indo-Iranian bhag and Slavic bog &quot;god.&quot; A similar term in Middle Persian is the name Mithradāt (Mehrdad in New Persian), known in English by its borrowed Hellenistic form Mithridates, meaning &quot;Given by Mithra&quot; (dāt is the more archaic form of dād, related to Sanskrit dāt, Latin dat and English donor), ultimately borrowed from Persian Mehrdad. There are a number of other locations whose names are compounds of the Middle Persian word bagh, including Baghlan and Bagram in Afghanistan, Baghshan in Iran itself, and Baghdati in Georgia, which likely share the same etymological Iranic origins.

### test_query1449 · negative_test_query1449_00004 · PARTIAL

Windows 266032 / 1348157 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 19610 passage 3

Shares Baghdad rapidly becoming a commercial and intellectual center and housing the House of Wisdom, with different city history.

Evaluation | Training
---|---
در حدود یک نسل پس از پیدایش بغداد، این شهر به قطب علم‌آموزی و تجارت تبدیل گشت. خانه حکمت نام مؤسسه‌ای بود که به کار ترجمهٔ متون یونانی، پارسی میانه و سریانی اختصاص یافته بود. برمکیان خاندان با نفوذی بودند که وظیفهٔ آنان گرد آوردن تحصیل‌کردگان از دانشگاه گندی‌شاپور ایران و معرفی یونانیان و علوم هند به جهان عرب بود. برخی معتقدند که جمعیت این شهر بیش از یک میلیون نفر بوده و این در حالیست که برخی دیگر فقط به وجود بخشی از این تعداد اعتقاد دارند. در این دوران محل بسیاری از داستان‌های شهرزاد از سری داستان‌های «هزار و یک شب» در بغداد بوده‌است. | Baghdad (; ) is the capital of Iraq and the second-largest city in the Arab world after Cairo. It is located on the Tigris river. In 762 AD, Baghdad was chosen as the capital of the Abbasid Caliphate, and became its most notable major development project. Within a short time, the city evolved into a significant cultural, commercial, and intellectual center of the Muslim world. This, in addition to housing several key academic institutions, including the House of Wisdom, as well as a multiethnic and multi-religious environment, garnered it a worldwide reputation as the &quot;Center of Learning&quot;.

### test_query1449 · negative_test_query1449_00004 · PARTIAL

Windows 266032 / 806428 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_mhret.jsonl` line 322 passage 0

Shares Baghdad as an intellectual center and House of Wisdom translating foreign works, with distinct social and Golden Age context.

Evaluation | Training
---|---
در حدود یک نسل پس از پیدایش بغداد، این شهر به قطب علم‌آموزی و تجارت تبدیل گشت. خانه حکمت نام مؤسسه‌ای بود که به کار ترجمهٔ متون یونانی، پارسی میانه و سریانی اختصاص یافته بود. برمکیان خاندان با نفوذی بودند که وظیفهٔ آنان گرد آوردن تحصیل‌کردگان از دانشگاه گندی‌شاپور ایران و معرفی یونانیان و علوم هند به جهان عرب بود. برخی معتقدند که جمعیت این شهر بیش از یک میلیون نفر بوده و این در حالیست که برخی دیگر فقط به وجود بخشی از این تعداد اعتقاد دارند. در این دوران محل بسیاری از داستان‌های شهرزاد از سری داستان‌های «هزار و یک شب» در بغداد بوده‌است. | The Islamic Golden Age coincided with the Middle Ages in the Muslim world, starting with the rise of Islam and establishment of the first Islamic state in 622. The end of the age is variously given as 1258 with the Mongolian Sack of Baghdad, or 1492 with the completion of the Christian Reconquista of the Emirate of Granada in Al-Andalus, Iberian Peninsula. During the reign of the Abbasid caliph Harun ar-Rashid (786 to 809), the legendary House of Wisdom was inaugurated in Baghdad where scholars from various parts of the world sought to translate and gather all the known world&#x27;s knowledge into Arabic. The Abbasids were influenced by the Quranic injunctions and hadiths, such as &quot;the ink of a scholar is more holy than the blood of a martyr,&quot; that stressed the value of knowledge. The major Islamic capital cities of Baghdad, Cairo, and Córdoba became the main intellectual centers for science, philosophy, medicine, and education. During this period, the Muslim world was a collection of cultures; they drew together and advanced the knowledge gained from the ancient Greek, Roman, Persian,

### test_query1449 · negative_test_query1449_00005 · PARTIAL

Windows 266034 / 1463690 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 1542 passage 6

Shares Mongols destroying much of Baghdad in 1258 and its prolonged decline, with separate casualty and demographic details.

Evaluation | Training
---|---
ا تا ۱۰ فوریهٔ سال ۱۲۵۸ یعنی زمان حملهٔ مغولان تحت فرماندهی هولاکو خان به آن حفظ نمود. مغول‌ها حدود ۸۰۰۰۰۰ نفر از ساکنان شهر از جمله خلیفهٔ عباسی مستعصم را قتل‌عام و بخش وسیعی از شهر را نابود ساختند. کانال‌های مجرای آب و سدها که شکل‌دهندهٔ سیستم آبرسانی شهر بودند نیز به نابودی کشانده شدند. غارتگری بغداد به حکومت خلفای عباسی پایان داد. ضربه‌ای که تمدن اسلامی هیچ‌گاه از آن بهبودی کامل نیافت. | For much of the Abbasid era, during the Islamic Golden Age, Baghdad was the largest city in the world. Its population peaked at more than one million people. The city was largely destroyed at the hands of the Mongol Empire in 1258, resulting in a decline that would linger through many centuries due to frequent plagues and multiple successive empires. With the recognition of Iraq as an independent state (formerly the British Mandate of Mesopotamia) in 1932, Baghdad gradually regained some of its former prominence as a significant center of Arab culture, with a population variously estimated at 6 or over 7 million. Compared to its large population, it has a small area at just 673 square kilometers (260 sq mi).

### test_query1449 · negative_test_query1449_00005 · PARTIAL

Windows 266034 / 1217271 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_w2.jsonl` line 4268 passage 2

Shares Hulagu&#x27;s Mongol siege of 1258 ending Abbasid rule and devastating Baghdad, with independent military and biographical details.

Evaluation | Training
---|---
ا تا ۱۰ فوریهٔ سال ۱۲۵۸ یعنی زمان حملهٔ مغولان تحت فرماندهی هولاکو خان به آن حفظ نمود. مغول‌ها حدود ۸۰۰۰۰۰ نفر از ساکنان شهر از جمله خلیفهٔ عباسی مستعصم را قتل‌عام و بخش وسیعی از شهر را نابود ساختند. کانال‌های مجرای آب و سدها که شکل‌دهندهٔ سیستم آبرسانی شهر بودند نیز به نابودی کشانده شدند. غارتگری بغداد به حکومت خلفای عباسی پایان داد. ضربه‌ای که تمدن اسلامی هیچ‌گاه از آن بهبودی کامل نیافت. | Hulagu Khan, also known as Hülegü or Hulegu (&quot;Hulâgu xân&quot;; Arabic: هولاكو خان/ هَلَاوُن; ; 8 February 1265), was a Mongol ruler who conquered much of Western Asia. Son of Tolui and the Keraite princess Sorghaghtani Beki, he was a grandson of Genghis Khan and brother of Ariq Böke, Möngke Khan, and Kublai Khan. Hulagu&#x27;s army greatly expanded the southwestern portion of the Mongol Empire, founding the Ilkhanate of Persia, a precursor to the eventual Safavid dynasty, and then the modern state of Iran. Under Hulagu&#x27;s leadership, the siege of Baghdad (1258) destroyed Baghdad&#x27;s standing in the Islamic world and weakened Damascus, causing a shift of Islamic influence to the Mamluk Sultanate in Cairo and ended the Abbasid Dynasty.

### test_query1450 · negative_test_query1450_00000 · PARTIAL

Windows 266038 / 532260 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12338 passage 5

Shares Aristophanes&#x27; initial four entities, Eros born of Night and union with Chaos yielding birds, with other accounts and embellishment.

Evaluation | Training
---|---
در پرندگان آریستوفان ابتدا آشوب، شب، اربوس و تارتاروس پدید آمدند، و از شب اروس، و از اروس و آشوب پرندگان پدید آمد. | quite primordial, since he was the child of Night (Nyx).See the article [http://www.theoi.com/Protogenos/Eros.html Eros] at the Theoi Project. Aristophanes (c. 400 BC), influenced by Orphism, relates the birth of Eros: At the beginning there was only Chaos, Night (Nyx), Darkness (Erebus), and the Abyss (Tartarus). Earth, the Air and Heaven had no existence. Firstly, blackwinged Night laid a germless egg in the bosom of the infinite deeps of Darkness, and from this, after the revolution of long ages, sprang the graceful Love (Eros) with his glittering golden wings, swift as the whirlwinds of the tempest. He mated in the deep Abyss with dark Chaos, winged like himself, and thus hatched forth our race, which was the first to see the light. Son of Aphrodite [Hera addresses Athena:] “We must have a word with Aphrodite. Let us go together and ask her to persuade her boy [Eros], if that is possible, to loose an arrow at Aeetes’ daughter, Medea of the many spells, and make her fall in love with Jason . . .” (Apollonius of Rhodes, Argonautica 3. 25 ff – a Greek epic of the 3rd

### test_query1450 · negative_test_query1450_00000 · PARTIAL

Windows 266038 / 532259 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12338 passage 4

Shares Eros born of Night, with different details of early deities and origins.

Evaluation | Training
---|---
در پرندگان آریستوفان ابتدا آشوب، شب، اربوس و تارتاروس پدید آمدند، و از شب اروس، و از اروس و آشوب پرندگان پدید آمد. | an Mysteries featured Eros as a very original god, but not quite primordial, since he was the child of Night (Nyx).See the article [http://www.theoi.com/Protogenos/Eros.html Eros] at the Theoi Project. Aristophanes (c.

### test_query1454 · negative_test_query1454_00000 · PARTIAL

Windows 266076 / 1513745 · Qwen rank 1 · Bison SAME · `wikipedia_chains/ctx_wtrain.jsonl` line 7983 passage 15

Shared festival identity and landmarks, with different claims about their size rankings.

Evaluation | Training
---|---
ادمونتون یک مرکز فرهنگی، دولتی و آموزشی به‌شمار می‌رود و میزبان جشنواره‌های سالانه‌ای است که لقب «شهر جشنواره‌های کانادا» را گرفته‌است. این شهر بزرگترین بازار آمریکای شمالی، وست ادمونتون مال (بزرگترین مرکز از سال ۱۹۸۱ تا ۲۰۰۴)، و پارک قلعه ادمونتون، بزرگترین موزه تاریخی کانادا، را داراست. | Edmonton is a cultural, governmental and educational centre. It hosts a year-round slate of festivals, reflected in the nickname &quot;Canada&#x27;s Festival City&quot;. It is home to Canada&#x27;s largest mall, West Edmonton Mall (the world&#x27;s largest mall from 1981 until 2004); and Fort Edmonton Park, Canada&#x27;s largest living history museum.

### test_query1454 · negative_test_query1454_00000 · PARTIAL

Windows 266076 / 763095 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 9137 passage 6

Shares Edmonton&#x27;s many annual festivals and nickname Festival City, with separate kinds of events and city landmarks.

Evaluation | Training
---|---
ادمونتون یک مرکز فرهنگی، دولتی و آموزشی به‌شمار می‌رود و میزبان جشنواره‌های سالانه‌ای است که لقب «شهر جشنواره‌های کانادا» را گرفته‌است. این شهر بزرگترین بازار آمریکای شمالی، وست ادمونتون مال (بزرگترین مرکز از سال ۱۹۸۱ تا ۲۰۰۴)، و پارک قلعه ادمونتون، بزرگترین موزه تاریخی کانادا، را داراست. | This is an incomplete list of festivals in Edmonton, a city in the province of Alberta, Canada. Edmonton plays host to several large festivals each year, hence its local nickname as &#x27;the Festival City.&#x27; This list includes festivals of diverse types, including regional festivals, commerce festivals, fairs, food festivals, arts festivals, religious festivals, folk festivals, and recurring festivals on holidays.

### test_query1454 · negative_test_query1454_00001 · PARTIAL

Windows 266077 / 428757 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 1688 passage 13

Shares Edmonton&#x27;s North Saskatchewan river-valley park network as the largest in North America, with different comparison and footprint details.

Evaluation | Training
---|---
ادمونتون بالاترین مقدار سرانه پارک را در میان شهرهای کانادا را دارد و وجود فضای سرسبز از جذابیت‌های خاص این شهر به‌شمار می‌آید. دره رودخانه ادمونتون به منزله طولانی‌ترین امتداد پارک شهری متصل در آمریکای شمالی است و ۲۲ برابر بزرگتر از پارک مرکزی شهر نیویورک است. | Edmonton&#x27;s North Saskatchewan River valley parks system is the largest system of urban parks in North America, and covers both sides of the river valley&#x27;s course through Edmonton.

### test_query1454 · negative_test_query1454_00001 · PARTIAL

Windows 266077 / 1103637 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 1391 passage 9

Shares the extensive continuous Edmonton river-valley park system, with separate park statistics, trails and geographic extent.

Evaluation | Training
---|---
ادمونتون بالاترین مقدار سرانه پارک را در میان شهرهای کانادا را دارد و وجود فضای سرسبز از جذابیت‌های خاص این شهر به‌شمار می‌آید. دره رودخانه ادمونتون به منزله طولانی‌ترین امتداد پارک شهری متصل در آمریکای شمالی است و ۲۲ برابر بزرگتر از پارک مرکزی شهر نیویورک است. | The North Saskatchewan River valley parks system, also known as the Ribbon of Green or the River Valley Parks, is a continuous collection of urban parks around the North Saskatchewan River valley in the Edmonton Metropolitan Region of Alberta, Canada. The park system encompasses over of parkland, making it the largest contiguous area of urban parkland in the country. The park system is made up of over 30 provincial and municipal parks situated around the river from Devon to Fort Saskatchewan, with trails connecting most of the parks together.

### test_query1454 · negative_test_query1454_00003 · PARTIAL

Windows 266079 / 1146659 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 5698 passage 2

Shares Edmonton&#x27;s rank, northern position and demonym, with population figures from different years.

Evaluation | Training
---|---
در سرشماری شهری سال ۲۰۱۶ جمعیت این شهر ۸۹۹٬۴۴۷ نفر بوده‌است و دومین شهر بزرگ آلبرتا و پنجمین شهر بزرگ کانادا محسوب می‌شود. این جمعیت ۶۶ درصد از کل جمعیت کلان شهر ادمونتون و حومه را نشان می‌دهد که در سال ۲۰۱۵ برابر ۱٬۳۶۳٬۳۰۰ بوده‌است. ادمونتون در میان شهرهای شمال آمریکای شمالی با جمعیت شهری بیش از یک میلیون نفر بیشترین جمعیت را دارد. به ساکنان ادمونتون، ادمونتونیَن گفته می‌شود. | As of 2021, Edmonton had a city population of 1,010,899 and a metropolitan population of 1,418,118, making it the fifth-largest city and sixth-largest metropolitan area (CMA) in Canada. Edmonton is both the northernmost city and metropolitan area in North America to have a population of over one million. A resident of Edmonton is known as an Edmontonian.

### test_query1454 · negative_test_query1454_00004 · PARTIAL

Windows 266080 / 1146661 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 5698 passage 7

Shares Edmonton&#x27;s river, metropolitan role and surrounding central Alberta region, with different corridor and density details.

Evaluation | Training
---|---
علی رغم جمعیت بیش از یک میلیون نفر، تراکم شهری در این مکان بسیار پایین است با توجه مساحت شهر ادمونتون که ۶۸۴٫۳۷ کیلومتر مربع است تراکم جمعیت در هر کیلومتر مربع ۱٬۱۸۶٫۸ نفر است. و رودخانه ساسکاچوان شمالی از میان آن می‌گذرد. ادمونتون مرکز منطقه ادمونتون مرکزی است که توسط منطقه آلبرتای مرکزی احاطه شده‌است. | Edmonton ( ) is the capital city of the Canadian province of Alberta. Edmonton is situated on the North Saskatchewan River and is the centre of the Edmonton Metropolitan Region, which is surrounded by Alberta&#x27;s central region. The city anchors the northern end of what Statistics Canada defines as the &quot;Calgary–Edmonton Corridor,&quot; a region spanning between Edmonton and the city of Calgary, which includes the many smaller municipalities between the two.

### test_query1454 · negative_test_query1454_00004 · PARTIAL

Windows 266080 / 745268 · Qwen rank 5 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 6810 passage 5

Shares the North Saskatchewan River location and centrality in the Edmonton region surrounded by central Alberta, with distinct city statistics.

Evaluation | Training
---|---
علی رغم جمعیت بیش از یک میلیون نفر، تراکم شهری در این مکان بسیار پایین است با توجه مساحت شهر ادمونتون که ۶۸۴٫۳۷ کیلومتر مربع است تراکم جمعیت در هر کیلومتر مربع ۱٬۱۸۶٫۸ نفر است. و رودخانه ساسکاچوان شمالی از میان آن می‌گذرد. ادمونتون مرکز منطقه ادمونتون مرکزی است که توسط منطقه آلبرتای مرکزی احاطه شده‌است. | Edmonton is the capital city of the Canadian province of Alberta. Edmonton is on the North Saskatchewan River and is the centre of the Edmonton Capital Region, which is surrounded by Alberta&#x27;s central region. The city anchors the north end of what Statistics Canada defines as the &quot;Calgary–Edmonton Corridor&quot;.

### test_query1456 · negative_test_query1456_00001 · PARTIAL

Windows 266093 / 490650 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 6281 passage 10

Shares HSBC&#x27;s 1865 Hong Kong origins and connection to the Hongkong and Shanghai Banking Corporation, with different subsequent corporate history.

Evaluation | Training
---|---
بانک ایچ‌اس‌بی‌سی در سال ۱۸۶۵ میلادی توسط بانکدار اسکاتلندی توماس ساترلند، در هنگ‌کنگ تأسیس شد و با متحول ساختن شرکت سهامی بانکداری هنگ‌کنگ و شانگهای (hong kong &amp; Shanghahi Banking Corporation) در قرن ۱۹ آغاز به کار کرد. ایچ‌اس‌بی‌سی از طریق فرایند خریداری و ادغام در قالب شرکت‌های تابعه، خود را با بازار جهانی تطبیق داد. این استراتژی که در دهه ۱۹۵۰ شکل گرفت، با یکی از بزرگ‌ترین موارد ادغام بانک‌ها در تاریخ، یعنی خرید بانک میدلند در سال ۱۹۹۲، به اوج خود رسید. | HSBC Holdings PLC is a British multinational banking and financial services holding company, tracing its origin to a hong in Hong Kong. It is the world&#x27;s seventh largest bank by total assets and the largest in Europe with total assets of US$2.374 trillion (as of December 2016). It was established in its present form in London in 1991 by The Hongkong and Shanghai Banking Corporation Limited to act as a new group holding company. The origins of the bank lie mainly in Hong Kong and to a lesser extent in Shanghai, where branches were first opened in 1865. The HSBC name is derived from the initials of the Hongkong and Shanghai Banking Corporation. The company was first formally incorporated in 1866. The company continues to see both the United Kingdom and Hong Kong as its &quot;home markets&quot;.

### test_query1459 · negative_test_query1459_00001 · PARTIAL

Windows 266118 / 572047 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 14970 passage 5

Shares the Indo-European cognates Deva, Zeus, deus, French and English deity terms, with separate etymological and local history.

Evaluation | Training
---|---
دێولان از دو کلمه (دیو) به معنی خدا (واژهٔ دیو در اوستا به صورت دَئوَ و در پهلوی دِو و در فارسی دیو گفته می‌شود. در زبان هند باستان دِوَ یا دَئوه به معنی فروغ و روشنائی و نام خداست. اشتقاق این واژه در میان اقوام آریائی نیز معنی خدا دارد چنان‌که در یونانی زئوس و در لاتینی دَئوس در فرانسه دی‌اُ و در انگلیسی دِئیتی و در ایرلندی دیابکار می‌رود.)،و واژه ( لان)جا و مکان (در لغت نامه دهخدا به معنی جا و مکان است) که معنی کلی (دیولان) جایگاه خدا می‌باشد.در کتاب فرهنگ ویانا صفحه ۱۰۸ آمده است که (دی و لان، (پ)خانه دیو ، خانه خدا . در آئین کهن کردی قبل از زرتشت دیو به معنی خدا بوده است.این اسم هم از آن دوران مانده است و نزدیک | The English language word &quot;deity&quot; derives from Old French deité, the Latin deitatem or &quot;divine nature&quot;, coined by Augustine of Hippo from deus (&quot;god&quot;). Deus is related through a common Proto-Indo-European language (PIE) origin to &#42;deiwos. According to Douglas Harper, the PIE root &#42;dewos- yields the ancient Indian word Deva meaning &quot;to gleam, a shining one,&quot; from &#42;div- &quot;to shine&quot;, and it is a cognate with Greek language dios &quot;divine&quot; and Zeus, and Latin deus &quot;god&quot; (Old Latin deivos). Deva is masculine, and the related feminine equivalent is devi.Monier Monier-Williams, A Sanskrit-English Dictionary” Etymologically and Philologically Arranged to cognate Indo-European Languages, Motilal Banarsidass, page 496 Etymologically, the cognates of Devi are Latin dea and Greek thea. In Old Persian, daiva- means &quot;demon, evil god&quot;, while in Sanskrit it means the opposite, referring to the &quot;heavenly, divine, terrestrial things of high excellence, exalted, shining ones&quot;.Klaus Klostermaier (2010), A Survey of Hinduism, 3rd Edition, State University of New York Press, ISBN 978-0791470824,

### test_query1459 · negative_test_query1459_00002 · DIFFERENT

Windows 266120 / 1358945 · Qwen rank 3 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 22615 passage 4

Different locations and figures; the common highest-literacy ranking is generic.

Evaluation | Training
---|---
شهر دهگلان از نظر سطح سواد، با توجه به آمار ارائه شده در طرح سرشماری عمومی نفوس و مسکن (۱۳۹۰) دارای رتبه اول در سطح استان بوده و بیش از ۹۰ درصد جمعیت این شهرستان باسواد هستند. | 7.0% of the population has a tertiary education (the equal second highest in the province after Metlili), and another 16.6% has competed secondary education. The overall literacy rate is 89.4% (the highest in the province), and is 95.3% among males (equal highest in the province) and 83.2% among females (highest in the province).

### test_query146 · negative_test_query146_00004 · PARTIAL

Windows 254204 / 605650 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17331 passage 9

Shares Hogwarts houses named for their founders, including Rowena Ravenclaw, with separate etymology and other founder details.

Evaluation | Training
---|---
ریونکلا (به انگلیسی: Ravenclaw به معنی چنگال زاغ) در سری داستان‌های هری پاتر نام یکی از گروه‌های مدرسهٔ علوم و فنون جادوگری هاگوارتز است. نام این گروه به نام بنیان‌گذار آن (روونا ریونکلا) نامگذاری شده‌است. | of the greatest witches and wizards of the age&quot;: Godric Gryffindor, Helga Hufflepuff, Rowena Ravenclaw, and Salazar Slytherin. The founders served as Hogwarts&#x27; first teachers, and each of the Hogwarts houses is named after one of the founders. Godric Gryffindor Godric Gryffindor hailed from a moor that is now known as Godric&#x27;s Hollow, a small West Country village.

### test_query1462 · negative_test_query1462_00000 · PARTIAL

Windows 266143 / 589395 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 6

Shares integer spin and bosons sharing quantum states unlike fermions, with different statistical and compositional details.

Evaluation | Training
---|---
در فیزیک ذرات، بوزون‌ها (انگلیسی:Boson) ذره‌هایی با عدد اسپین غیر کسری هستند که از آمار بوز-اینشتین پیروی می‌کنند و بر اساس نام ساتیندرا بوز نام‌گذاری شده‌اند. در مقابل آن‌ها فرمیون‌ها با عدد اسپینِ نیم-درست هستند که از آمار فرمی-دیراک پیروی می‌کنند. بوزون‌ها برخلاف فرمیون‌ها از اصل پاولی پیروی نمی‌کنند و می‌توانند چندین بوزون هم‌زمان در یک حالت کوانتومی قرار گیرند. | the Higgs boson (spin-0) is responsible for the intrinsic mass of particles. Bosons differ from fermions in the fact that multiple bosons can occupy the same quantum state (Pauli exclusion principle). Also, bosons can be either elementary, like photons, or a combination, like mesons. The spin of bosons are integers instead of half integers. Gluons Gluons mediate the strong interaction, which join quarks and thereby form hadrons, which are either baryons (three

### test_query1462 · negative_test_query1462_00000 · PARTIAL

Windows 266143 / 589388 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 3

Shares integer-spin bosons with Bose–Einstein statistics and half-integer fermions with Fermi–Dirac statistics, with different properties and examples.

Evaluation | Training
---|---
در فیزیک ذرات، بوزون‌ها (انگلیسی:Boson) ذره‌هایی با عدد اسپین غیر کسری هستند که از آمار بوز-اینشتین پیروی می‌کنند و بر اساس نام ساتیندرا بوز نام‌گذاری شده‌اند. در مقابل آن‌ها فرمیون‌ها با عدد اسپینِ نیم-درست هستند که از آمار فرمی-دیراک پیروی می‌کنند. بوزون‌ها برخلاف فرمیون‌ها از اصل پاولی پیروی نمی‌کنند و می‌توانند چندین بوزون هم‌زمان در یک حالت کوانتومی قرار گیرند. | ting gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half-integer spin exhibit Fermi–Dirac statistics and are fermions. Particles of integer spin, in other words full-integer, exhibit Bose–Einstein statistics and are bosons. ;Elementary fermions: &#42;Matter particles &#42;&#42;Quarks: &#42;&#42;&#42; up, down &#42;&#42;&#42;charm, strange &#42;&#42;&#42;top, bottom &#42;&#42;Leptons: &#42;&#42;&#42;electron, electron neutrino (a.k.a., &quot;neutrino&quot;) &#42;&#42;&#42;muon, muon neutrino &#42;&#42;&#42;tau, tau neutrino &#42;Antimatter particles &#42;&#42;Antiquarks &#42;&#42;Antileptons ;Elementary bosons: &#42;Force particles (gauge bosons): &#42;&#42;photon &#42;&#42; gluon (numbering eight) &#42;&#42;W+, W−, and Z0 bosons &#42;&#42;graviton (hypothetical) &#42;Scalar boson &#42;&#42; Higgs boson A particle&#x27;s mass is quantified in units of energy versus the electron&#x27;s (electronvolts). Through conversion of energy into mass, any particle can be produced through collision of other particles at high energy, although the output

### test_query1462 · negative_test_query1462_00001 · PARTIAL

Windows 266144 / 589395 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 6

Shares integer versus half-integer spin and the elementary photon versus composite meson examples, with other properties and gluon details.

Evaluation | Training
---|---
بوزون‌ها ممکن است ساده و بنیادین باشند مانند فوتونها، یا مرکب باشند مثل مزونها. همهٔ بوزون‌ها دارای اسپین صحیح هستند؛ بر خلاف فرمیون‌ها که دارای اسپین نیم-صحیح هستند. این با قضیهٔ اسپین-آمار مطابقت دارد: در تئوری میدان کوانتوم نسبیتی ذره‌ها با اسپین صحیح بوزون هستند و ذره‌ها با اسپین نیمه صحیح فرمیون هستند. | the Higgs boson (spin-0) is responsible for the intrinsic mass of particles. Bosons differ from fermions in the fact that multiple bosons can occupy the same quantum state (Pauli exclusion principle). Also, bosons can be either elementary, like photons, or a combination, like mesons. The spin of bosons are integers instead of half integers. Gluons Gluons mediate the strong interaction, which join quarks and thereby form hadrons, which are either baryons (three

### test_query1462 · negative_test_query1462_00001 · PARTIAL

Windows 266144 / 589388 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 3

Shares spin-statistics distinction and photons as bosons, with English particle classes and statistics.

Evaluation | Training
---|---
بوزون‌ها ممکن است ساده و بنیادین باشند مانند فوتونها، یا مرکب باشند مثل مزونها. همهٔ بوزون‌ها دارای اسپین صحیح هستند؛ بر خلاف فرمیون‌ها که دارای اسپین نیم-صحیح هستند. این با قضیهٔ اسپین-آمار مطابقت دارد: در تئوری میدان کوانتوم نسبیتی ذره‌ها با اسپین صحیح بوزون هستند و ذره‌ها با اسپین نیمه صحیح فرمیون هستند. | ting gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half-integer spin exhibit Fermi–Dirac statistics and are fermions. Particles of integer spin, in other words full-integer, exhibit Bose–Einstein statistics and are bosons. ;Elementary fermions: &#42;Matter particles &#42;&#42;Quarks: &#42;&#42;&#42; up, down &#42;&#42;&#42;charm, strange &#42;&#42;&#42;top, bottom &#42;&#42;Leptons: &#42;&#42;&#42;electron, electron neutrino (a.k.a., &quot;neutrino&quot;) &#42;&#42;&#42;muon, muon neutrino &#42;&#42;&#42;tau, tau neutrino &#42;Antimatter particles &#42;&#42;Antiquarks &#42;&#42;Antileptons ;Elementary bosons: &#42;Force particles (gauge bosons): &#42;&#42;photon &#42;&#42; gluon (numbering eight) &#42;&#42;W+, W−, and Z0 bosons &#42;&#42;graviton (hypothetical) &#42;Scalar boson &#42;&#42; Higgs boson A particle&#x27;s mass is quantified in units of energy versus the electron&#x27;s (electronvolts). Through conversion of energy into mass, any particle can be produced through collision of other particles at high energy, although the output

### test_query1462 · negative_test_query1462_00001 · PARTIAL

Windows 266144 / 589399 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 8

Shares classification by spin via the spin-statistics theorem, with different boson examples and hypotheses.

Evaluation | Training
---|---
بوزون‌ها ممکن است ساده و بنیادین باشند مانند فوتونها، یا مرکب باشند مثل مزونها. همهٔ بوزون‌ها دارای اسپین صحیح هستند؛ بر خلاف فرمیون‌ها که دارای اسپین نیم-صحیح هستند. این با قضیهٔ اسپین-آمار مطابقت دارد: در تئوری میدان کوانتوم نسبیتی ذره‌ها با اسپین صحیح بوزون هستند و ذره‌ها با اسپین نیمه صحیح فرمیون هستند. | particle physics&#x27; Standard Model, science&#x27;s most experimentally successful theory. Many elaborations upon and theories beyond the Standard Model, including the extremely popular supersymmetry, double the number of elementary particles by hypothesizing that each known particle associates with a &quot;shadow&quot; partner far more massive, although all such superpartners remain undiscovered. Meanwhile, an elementary boson mediating gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half

### test_query1462 · negative_test_query1462_00002 · PARTIAL

Windows 266145 / 788241 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 12678 passage 5

Shares antisymmetric fermion wavefunctions changing sign under exchange and Pauli exclusion, with different boson and electron examples.

Evaluation | Training
---|---
بر اساس تعریف، بوزون‌ها ذره‌هایی هستند که از آمار بوز انیشتین پیروی می‌کنند. در یک سامانه کوانتومیِ دو-ذره، برای بوزون‌ها تابع موج سامانه متقارن است. به بیانی ساده و نه چندان درست، می‌شود گفت که وقتی جای ۲ بوزون با هم عوض شود، تابع موج سامانه نمی‌دگرد، در حالی که فرمیون‌ها از آمار فرمی-دیراک و اصل طرد پاولی پیروی می‌کنند و برخلاف بوزون‌ها در یک سامانهٔ کوانتومی دو-ذره، تابع موج سامانه باید نامتقارن باشد به بیان ساده وقتی جای دو فرمیون عوض شود، تابع موج سامانه منفی خواهد شد. | Fermi heap and Fermi hole refer to two closely related quantum phenomena that occur in many-electron atoms. They arise due to the Pauli exclusion principle, according to which no two electrons can be in the same quantum state in a system (which, accounting for electrons&#x27; spin, means that there can be up to two electrons in the same orbital). Due to indistinguishability of elementary particles, the probability of a measurement yielding a certain eigenvalue must be invariant when electrons are exchanged, which means that the probability amplitude must either remain the same or change sign. For instance, consider an excited state of the helium atom in which electron 1 is in the 1s orbital and electron 2 has been excited to the 2s orbital. It is not possible, even in principle, to distinguish electron 1 from electron 2. In other words, electron 2 might be in the 1s orbital with electron 1 in the 2s orbital. As they are fermions, electrons must be described by an anti-symmetric wavefunction which must change sign under electron exchange, resulting in either a Fermi hole (having a lower

### test_query1462 · negative_test_query1462_00005 · PARTIAL

Windows 266148 / 589388 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 3

Shares elementary particle classes and spin-statistics distinction, with a much fuller English particle inventory.

Evaluation | Training
---|---
همهٔ ذره‌های بنیادین که ما می‌شناسیم یا بوزون هستند یا فرمیون. ذره‌ها با اسپین نیمه درست را فرمیون و ذره‌ها با اسپین درست بوزون‌ها هستند. در مکانیک کوانتومی این مشاهده کاملاً تجربی است در حالی که در مکانیک کوانتوم نسبیتی بنا به قضیهٔ اسپین-آمار، ذرات با اسپین نیمه صحیح نمی‌توانند بوزون و ذرات با اسپین صحیح نمی‌توانند فرمیون باشند. | ting gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half-integer spin exhibit Fermi–Dirac statistics and are fermions. Particles of integer spin, in other words full-integer, exhibit Bose–Einstein statistics and are bosons. ;Elementary fermions: &#42;Matter particles &#42;&#42;Quarks: &#42;&#42;&#42; up, down &#42;&#42;&#42;charm, strange &#42;&#42;&#42;top, bottom &#42;&#42;Leptons: &#42;&#42;&#42;electron, electron neutrino (a.k.a., &quot;neutrino&quot;) &#42;&#42;&#42;muon, muon neutrino &#42;&#42;&#42;tau, tau neutrino &#42;Antimatter particles &#42;&#42;Antiquarks &#42;&#42;Antileptons ;Elementary bosons: &#42;Force particles (gauge bosons): &#42;&#42;photon &#42;&#42; gluon (numbering eight) &#42;&#42;W+, W−, and Z0 bosons &#42;&#42;graviton (hypothetical) &#42;Scalar boson &#42;&#42; Higgs boson A particle&#x27;s mass is quantified in units of energy versus the electron&#x27;s (electronvolts). Through conversion of energy into mass, any particle can be produced through collision of other particles at high energy, although the output

### test_query1462 · negative_test_query1462_00005 · PARTIAL

Windows 266148 / 589399 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 8

Shares classification of all elementary particles by spin into bosons and fermions and spin-statistics attribution, with different additional theory.

Evaluation | Training
---|---
همهٔ ذره‌های بنیادین که ما می‌شناسیم یا بوزون هستند یا فرمیون. ذره‌ها با اسپین نیمه درست را فرمیون و ذره‌ها با اسپین درست بوزون‌ها هستند. در مکانیک کوانتومی این مشاهده کاملاً تجربی است در حالی که در مکانیک کوانتوم نسبیتی بنا به قضیهٔ اسپین-آمار، ذرات با اسپین نیمه صحیح نمی‌توانند بوزون و ذرات با اسپین صحیح نمی‌توانند فرمیون باشند. | particle physics&#x27; Standard Model, science&#x27;s most experimentally successful theory. Many elaborations upon and theories beyond the Standard Model, including the extremely popular supersymmetry, double the number of elementary particles by hypothesizing that each known particle associates with a &quot;shadow&quot; partner far more massive, although all such superpartners remain undiscovered. Meanwhile, an elementary boson mediating gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half

### test_query1462 · negative_test_query1462_00005 · PARTIAL

Windows 266148 / 589395 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 6

Shares integer boson spin versus half-integer fermion spin, with distinct exclusion and composition details.

Evaluation | Training
---|---
همهٔ ذره‌های بنیادین که ما می‌شناسیم یا بوزون هستند یا فرمیون. ذره‌ها با اسپین نیمه درست را فرمیون و ذره‌ها با اسپین درست بوزون‌ها هستند. در مکانیک کوانتومی این مشاهده کاملاً تجربی است در حالی که در مکانیک کوانتوم نسبیتی بنا به قضیهٔ اسپین-آمار، ذرات با اسپین نیمه صحیح نمی‌توانند بوزون و ذرات با اسپین صحیح نمی‌توانند فرمیون باشند. | the Higgs boson (spin-0) is responsible for the intrinsic mass of particles. Bosons differ from fermions in the fact that multiple bosons can occupy the same quantum state (Pauli exclusion principle). Also, bosons can be either elementary, like photons, or a combination, like mesons. The spin of bosons are integers instead of half integers. Gluons Gluons mediate the strong interaction, which join quarks and thereby form hadrons, which are either baryons (three

### test_query1462 · negative_test_query1462_00006 · PARTIAL

Windows 266149 / 496223 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 7095 passage 5

Shares classical Maxwell–Boltzmann behavior at sufficiently low density and separate Bose and Fermi behavior otherwise, with additional wavelength and temperature details.

Evaluation | Training
---|---
در سامانه‌های بزرگ تفاوت میان آمار بوزونی و فرمیونی فقط در غلظت‌های بالا معلوم می‌شود. در غلظت‌های پایین، هر دو سیستم با دقت خوبی از توزیع ماکسول-بولتزمن پیروی می‌کنند. | In physics, the thermal de Broglie wavelength (formula_1) is roughly the average de Broglie wavelength of the gas particles in an ideal gas at the specified temperature. We can take the average interparticle spacing in the gas to be approximately (&quot;V&quot;/&quot;N&quot;) where V is the volume and N is the number of particles. When the thermal de Broglie wavelength is much smaller than the interparticle distance, the gas can be considered to be a classical or Maxwell–Boltzmann gas. On the other hand, when the thermal de Broglie wavelength is on the order of or larger than the interparticle distance, quantum effects will dominate and the gas must be treated as a Fermi gas or a Bose gas, depending on the nature of the gas particles. The critical temperature is the transition point between these two regimes, and at this critical temperature, the thermal wavelength will be approximately equal to the interparticle distance. That is, the quantum nature of the gas will be evident for

### test_query1462 · negative_test_query1462_00007 · PARTIAL

Windows 266150 / 589388 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 3

Shares elementary particle classes and gauge boson examples, with English statistics, inventory and Higgs.

Evaluation | Training
---|---
همه ذرات بنیادی یا بوزون هستند یا فرمیون. بوزون‌های ساده یا بنیادی مشاهده شده، بوزون‌های پیمانه‌ای هستند مثل فوتون‌ها و بوزون‌های w, zو گلوئون. | ting gravitation—the graviton—remains hypothetical. Overview All elementary particles are—depending on their spin—either bosons or fermions. These are differentiated via the spin–statistics theorem of quantum statistics. Particles of half-integer spin exhibit Fermi–Dirac statistics and are fermions. Particles of integer spin, in other words full-integer, exhibit Bose–Einstein statistics and are bosons. ;Elementary fermions: &#42;Matter particles &#42;&#42;Quarks: &#42;&#42;&#42; up, down &#42;&#42;&#42;charm, strange &#42;&#42;&#42;top, bottom &#42;&#42;Leptons: &#42;&#42;&#42;electron, electron neutrino (a.k.a., &quot;neutrino&quot;) &#42;&#42;&#42;muon, muon neutrino &#42;&#42;&#42;tau, tau neutrino &#42;Antimatter particles &#42;&#42;Antiquarks &#42;&#42;Antileptons ;Elementary bosons: &#42;Force particles (gauge bosons): &#42;&#42;photon &#42;&#42; gluon (numbering eight) &#42;&#42;W+, W−, and Z0 bosons &#42;&#42;graviton (hypothetical) &#42;Scalar boson &#42;&#42; Higgs boson A particle&#x27;s mass is quantified in units of energy versus the electron&#x27;s (electronvolts). Through conversion of energy into mass, any particle can be produced through collision of other particles at high energy, although the output

### test_query1462 · negative_test_query1462_00007 · PARTIAL

Windows 266150 / 448395 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4299 passage 0

Shares boson and fermion classes and photon, W, Z and gluon gauge bosons, with a broader English Standard Model and Higgs.

Evaluation | Training
---|---
همه ذرات بنیادی یا بوزون هستند یا فرمیون. بوزون‌های ساده یا بنیادی مشاهده شده، بوزون‌های پیمانه‌ای هستند مثل فوتون‌ها و بوزون‌های w, zو گلوئون. | exactly. In more recent times, wave–particle duality has been shown to apply not only to photons but to increasingly massive particles as well. Interactions of particles in the framework of quantum field theory are understood as creation and annihilation of quanta of corresponding fundamental interactions. This blends particle physics with field theory. Classification By statistics Any subatomic particle, like any particle in the 3-dimensional space that obeys laws of quantum mechanics, can be either a boson (an integer spin) or a fermion (a half-integer spin). By composition The elementary particles of the Standard Model include: &#42; Six &quot;flavors&quot; of quarks: up, down, bottom, top, strange, and charm; &#42; Six types of leptons: electron, electron neutrino, muon, muon neutrino, tau, tau neutrino; &#42; Twelve gauge bosons (force carriers): the photon of electromagnetism, the three W and Z bosons of the weak force, and the eight gluons of the strong force; &#42; The Higgs boson. Various extensions of the Standard Model predict the existence of an elementary graviton particle and

### test_query1462 · negative_test_query1462_00007 · PARTIAL

Windows 266150 / 589395 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16166 passage 6

Shares elementary photons as bosons and the distinction from fermions, with different examples and quantum properties.

Evaluation | Training
---|---
همه ذرات بنیادی یا بوزون هستند یا فرمیون. بوزون‌های ساده یا بنیادی مشاهده شده، بوزون‌های پیمانه‌ای هستند مثل فوتون‌ها و بوزون‌های w, zو گلوئون. | the Higgs boson (spin-0) is responsible for the intrinsic mass of particles. Bosons differ from fermions in the fact that multiple bosons can occupy the same quantum state (Pauli exclusion principle). Also, bosons can be either elementary, like photons, or a combination, like mesons. The spin of bosons are integers instead of half integers. Gluons Gluons mediate the strong interaction, which join quarks and thereby form hadrons, which are either baryons (three

### test_query1463 · negative_test_query1463_00005 · PARTIAL

Windows 266158 / 506414 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 8650 passage 1

Shares Parrotia persica as ironwood native to southern Azerbaijan and called Dəmirağac, with distinct park, wood and taxonomic details.

Evaluation | Training
---|---
در نزدیکی شهر لنکران یک منطقه گسترده از جنگل‌ها به نام پارک ملی هیرکان قرار دارد که در آن انواع گوناگون جانوران و گیاهان نگهداری می‌شوند. خلیج قزل آغاج دارای بیش از ۲۵۰ گونه گیاه، ۳۰ گونه ماهی و بیش از ۲۲۰ گونه پرنده است. لنکران همچنین برای درخت چوب آهن (Parrotia persica یا Ironwood) که با نام انجیلی نیز شناخته می‌شود مشهور است. این درخت به‌طور طبیعی در منطقه رشد می‌کند و در پارک ملی هیرکان نیز دیده می‌شود. بر اساس داستان‌های بومی چوب آهن تنها چوبی است که در آب فرو می‌رود، از این رو نام (چوب آهن یا دمیر آغاج) است. این چوب از گذشته تاکنون برای گرم کردن مورد استفاده قرار گرفته‌است، زیرا مدت زمان سوختن و گرمادهی آن | Parrotia persica (commonly called Persian ironwood) is a deciduous tree in the family Hamamelidaceae, closely related to the witch-hazel genus &quot;Hamamelis&quot;. It is native to northern Iran and southern Azerbaijan (where it is called &quot;Dəmirağac&quot;) and it is endemic in the Alborz mountains.

### test_query1464 · negative_test_query1464_00002 · PARTIAL

Windows 266165 / 1535101 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 11147 passage 10

Shares a highly diverse Antwerp population with roughly half of immigrant background, with different census and community details.

Evaluation | Training
---|---
زبان رسمی و غالب در شهر آنتورپ هلندی می باشد ولی اکثر افراد جامعه تسلط بالایی بر زبان انگلیسی دارند. بر اساس آخرین سر شماری، جمعیت آنتورپ در سال ۲۰۱۸ برابر با ۵۲۳٬۲۴۸ نفر بود. نکته قابل توجه اینجاست که بیش از نیمی از جمعبت آنتورپ (۵۰/۱ درصد از جمعیت آنتورپ) را افراد مهاجر و یا با پیشینه خانوادگی مهاجر تشکیل میدهند. به همین ترتیب نزدیک به ۵۸ درصد کودکانی که در آنتورپ متولد می شوند، دارای پیشینه خانوادگی غیر بومی ( غیر بلژیکی) هستند. این ارقام در نوع خود آنتورپ را به یکی از شهر های اروپا با تنوع نژادی بالا بدل کرده است. | The inhabitants of Antwerp are nicknamed Sinjoren (), after the Spanish honorific señor or French seigneur, &quot;lord&quot;, referring to the Spanish noblemen who ruled the city in the 17th century. The city&#x27;s population is very diverse, including about 180 nationalities; as of 2019, more than 50% of its population had a parent that was not a Belgian citizen at birth. A notable community is the Jewish one, as Antwerp is one of the only two cities in Europe (together with London and its Stamford Hill neighbourhood) that is home to a considerable Haredi population in the 21st century.

### test_query1467 · negative_test_query1467_00001 · PARTIAL

Windows 266191 / 1232217 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_w2.jsonl` line 7468 passage 3

Shares Narseh&#x27;s accession in 293, overthrow of Bahram III, Shapur I parentage and the Paikuli inscription, with distinct career and succession details.

Evaluation | Training
---|---
در نهایت، نرسه را در سال ۲۹۳ میلادی بر تخت پادشاهی نشست. تلاش‌های بهرام سوم بیهوده بود. او پس از چندماه سلطنت به‌دست نرسه خلع شد. بهرام سوم حتی مجال ضرب سکهٔ ویژه تاجگذاری خود را نیافت و همهٔ هواخواهان او به‌دست نرسه سرکوب شدند. در کتیبه پایکولی، نرسی مدعی شده‌است که از سوی پدرش —شاپور یکم— به جانشینی برگزیده شده‌است. | Narseh (New Persian: , &quot;Narsē&quot;, whose name is also sometimes written as Narses or Narseus) was seventh king (shah) of the Sasanian Empire from 293 to 303. He was the son of Shapur I . During the rule of his father Shapur I, Narseh had served as the governor of Sakastan, Sindh and Turan. Prior to becoming shah of Iran, he held the title of &quot;Great King of Armenia&quot;. Narseh overthrew the increasingly unpopular Bahram III in 293 with the support of most of the nobility, which thus makes him the first Sasanian shah to not ascend the throne as a crown prince. The circumstances of Narseh&#x27;s rise to power are detailed in the Paikuli inscription. Narseh was known for his tolerance of other religions.

### test_query1468 · negative_test_query1468_00004 · PARTIAL

Windows 266204 / 458823 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4856 passage 12

Shares Ceres as the first asteroid and Herschel&#x27;s star-like terminology, with different Pallas and classification details.

Evaluation | Training
---|---
زمانی که اجرام جدیدی در نزدیکی سرس کشف شدند، مشخص شد که سرس اولین عضو یک گروه جدید از اجرام است. در سال ۱۸۰۲ با کشف پالاس، ویلیام هرشل نام سیارک (مشابه ستاره) را برای این اجرام وضع کرد و نوشت: «آن‌ها شبیه ستاره‌هایی کوچک هستند و این شباهت چنان زیاد است که حتی با تلسکوپهای بسیار خوب هم به سختی از آن‌ها تشخیص داده می‌شوند.» از آن‌جایی که سرس اولین جرم کشف شده از این نوع بود، با توجه به سیستم جدید نامگذاری سیارات کوچک به نام سرس ۱ نامیده شد. در سال ۲۰۰۶، وجود تفاوت اساسی بین سیارک‌هایی مثل سرس و سیارات اصلی به‌طور وسیعی پذیرفته شد، گرچه تعریف دقیقی از «سیاره» هرگز فرمول‌بندی نشد. | considered to &quot;sprout jets and plumes&quot;. According to one of the scientists, &quot;The lines are becoming more and more blurred between comets and asteroids.&quot; In May 2016, significant asteroid data arising from the Wide-field Infrared Survey Explorer and NEOWISE missions have been questioned, but the criticism has yet to undergo peer review. Discovery The first asteroid to be discovered, Ceres, was found in 1801 by Giuseppe Piazzi, and was originally considered to be a new planet.Ceres is the largest asteroid and is now classified as a dwarf planet. All other asteroids are now classified as small Solar System bodies along with comets, centaurs, and the smaller trans-Neptunian objects. This was followed by the discovery of other similar bodies, which, with the equipment of the time, appeared to be points of light, like stars, showing little or no planetary disc, though readily distinguishable from stars due to their apparent motions. This prompted the astronomer Sir William Herschel to propose the term &quot;asteroid&quot;, coined in Greek as ἀστεροειδής asteroeidēs

### test_query1468 · negative_test_query1468_00004 · PARTIAL

Windows 266204 / 458824 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4856 passage 12

Shares Herschel coining asteroid to mean star-like, with different histories of nomenclature and discovery.

Evaluation | Training
---|---
زمانی که اجرام جدیدی در نزدیکی سرس کشف شدند، مشخص شد که سرس اولین عضو یک گروه جدید از اجرام است. در سال ۱۸۰۲ با کشف پالاس، ویلیام هرشل نام سیارک (مشابه ستاره) را برای این اجرام وضع کرد و نوشت: «آن‌ها شبیه ستاره‌هایی کوچک هستند و این شباهت چنان زیاد است که حتی با تلسکوپهای بسیار خوب هم به سختی از آن‌ها تشخیص داده می‌شوند.» از آن‌جایی که سرس اولین جرم کشف شده از این نوع بود، با توجه به سیستم جدید نامگذاری سیارات کوچک به نام سرس ۱ نامیده شد. در سال ۲۰۰۶، وجود تفاوت اساسی بین سیارک‌هایی مثل سرس و سیارات اصلی به‌طور وسیعی پذیرفته شد، گرچه تعریف دقیقی از «سیاره» هرگز فرمول‌بندی نشد. | rom stars due to their apparent motions. This prompted the astronomer Sir William Herschel to propose the term &quot;asteroid&quot;, coined in Greek as ἀστεροειδής asteroeidēs &#x27;star-like, star-shaped&#x27;, from Ancient Greek astēr &#x27;star, planet&#x27;. In the early second half of the nineteenth century, the terms &quot;asteroid&quot; and &quot;planet&quot; (not always qualified as &quot;minor&quot;) were still used interchangeably; for example, the [https://books.google.

### test_query1468 · negative_test_query1468_00004 · PARTIAL

Windows 266204 / 607787 · Qwen rank 5 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17503 passage 3

Shares Ceres and Pallas prompting recognition of asteroids distinct from major planets and no initial formal definition, with different chronology.

Evaluation | Training
---|---
زمانی که اجرام جدیدی در نزدیکی سرس کشف شدند، مشخص شد که سرس اولین عضو یک گروه جدید از اجرام است. در سال ۱۸۰۲ با کشف پالاس، ویلیام هرشل نام سیارک (مشابه ستاره) را برای این اجرام وضع کرد و نوشت: «آن‌ها شبیه ستاره‌هایی کوچک هستند و این شباهت چنان زیاد است که حتی با تلسکوپهای بسیار خوب هم به سختی از آن‌ها تشخیص داده می‌شوند.» از آن‌جایی که سرس اولین جرم کشف شده از این نوع بود، با توجه به سیستم جدید نامگذاری سیارات کوچک به نام سرس ۱ نامیده شد. در سال ۲۰۰۶، وجود تفاوت اساسی بین سیارک‌هایی مثل سرس و سیارات اصلی به‌طور وسیعی پذیرفته شد، گرچه تعریف دقیقی از «سیاره» هرگز فرمول‌بندی نشد. | th century, the terms &quot;planet&quot; and &quot;satellite&quot; were used interchangeably – although the latter would gradually become more prevalent in the following century. Until the mid-19th century, the number of &quot;planets&quot; rose rapidly because any newly discovered object directly orbiting the Sun was listed as a planet by the scientific community. 19th century In the 19th century astronomers began to realize that recently discovered bodies that had been classified as planets for almost half a century (such as Ceres, Pallas, and Vesta) were very different from the traditional ones. These bodies shared the same region of space between Mars and Jupiter (the asteroid belt), and had a much smaller mass; as a result they were reclassified as &quot;asteroids&quot;. In the absence of any formal definition, a &quot;planet&quot; came to be understood as any &quot;large&quot; body that orbited the Sun. Because there was a dramatic size gap between the asteroids and the planets, and the spate of new discoveries seemed to have ended after the discovery of Neptune in 1846, there was no apparent need to have a formal definition.

### test_query1468 · negative_test_query1468_00007 · PARTIAL

Windows 266208 / 458806 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4856 passage 3

Shares Ceres as the largest asteroid and a dwarf planet, with separate taxonomic controversy and size comparisons.

Evaluation | Training
---|---
سرس بزرگ‌ترین جرم کمربند سیارکی است. گاهی اوقات فرض می‌شود چون سرس جزو سیارات کوتوله طبقه‌بندی شده بنابراین دیگر سیارک محسوب نمی‌شود. به عنوان مثال، وبگاه اسپیس اعلام کرد که پالاس بزرگ‌ترین سیارک و سرس سیارهٔ کوتوله‌ای‌است که قبلاً در بین سیارک‌ها طبقه‌بندی شده بود. در حالیکه بخش پرسش و پاسخ اتحادیه بین‌المللی اخترشناسی در پُستی گفت: «سرس بزرگ‌ترین سیارک است (یا می‌توانیم بگوییم بود) و هنوز یک سیارک محسوب می‌شود.» گرچه سپس از «دیگر سیارک‌هایی» که مسیر سرس را می‌روند صحبت کرده و به عبارت دیگر دلالت می‌کند که سرس هنوز به عنوان یک سیارک محسوب می‌شود. | ler and are irregularly shaped; they are thought to be either surviving planetesimals or fragments of larger bodies. The dwarf planet Ceres is by far the largest asteroid, with a diameter of 975 km. The next largest are 4 Vesta and 2 Pallas, both with diameters of just over 500 km. Vesta is the only main-belt asteroid that can, on occasion, be visible to the naked eye. On some rare

### test_query147 · negative_test_query147_00002 · DIFFERENT

Windows 254210 / 1411183 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 39601 passage 5

Shares generic analgesic and anti-inflammatory claims without evidence of the same substance or matching use profile.

Evaluation | Training
---|---
مهم‌ترین اثرات گزارش شده عبارتند از: ضد درد، ضد التهاب، ضدعفونی‌کننده، قابض، ملین، ادرار آور، خلط‌آور و مقوی رحم. | érapeutiques ont affirmé que parmi tous ces avantages distinguent ses vertus analgésiques, anti-inflammatoires, neuroprotectrices, antitumorales, antiémétiques et orexigènes (stimulant l’appétit).

### test_query1470 · negative_test_query1470_00000 · PARTIAL

Windows 266217 / 1115802 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 2566 passage 6

Shares chloroquine preventing or treating malaria, with distinct resistance and product details.

Evaluation | Training
---|---
}}کلروکین داروییست که برای پیشگیری و درمان مالاریا در نواحی که ثابت شده مالاریا نسبت به اثرات آن حساس است به کار می‌رود. انواع معینی از مالاریا نوعاً به داروهای متفاوت یا بیشتری نیاز دارند. | Seguramente ante la noticia de que Estados Unidos aprobó pruebas con cloroquina (medicamento antimalaria) para combatir el coronavirus, te estarás preguntando qué es, y a qué edad se receta y por ende deseas saber más información sobre este, y por ello aquí te explicaremos para la duda no te invada. Qué es la cloroquina De acuerdo con la página Centros para el Control y Prevención de Enfermedades (CDC) explica que “a cloroquina (también conocida como fosfato de cloroquina) es un medicamento antipalúdico” y que este se encuentra disponible en Estados Unidos, únicamente bajo receta médica. Ante esto también informa que la cloroquina “vende bajo la marca comercial de Aralen y también como un medicamento genérico”, al igual que esta se encuentra disponible en pastillas que tienen dos tamaños: “150 mg de base (250 mg de sal) y 300 mg de base (500 mg de sal)”; de igual forma el sitio explica que la cloroquina se puede recetar para prevenir o para el tratamiento del paludismo. Un punto muy importante que probablemente te estarás cuestionando es el siguiente:

### test_query1470 · negative_test_query1470_00000 · PARTIAL

Windows 266217 / 1115803 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 2566 passage 6

Shares chloroquine&#x27;s preventive and therapeutic use for malaria, with separate indications, patient groups and adverse effects.

Evaluation | Training
---|---
}}کلروکین داروییست که برای پیشگیری و درمان مالاریا در نواحی که ثابت شده مالاریا نسبت به اثرات آن حساس است به کار می‌رود. انواع معینی از مالاریا نوعاً به داروهای متفاوت یا بیشتری نیاز دارند. | o explica que la cloroquina se puede recetar para prevenir o para el tratamiento del paludismo. Un punto muy importante que probablemente te estarás cuestionando es el siguiente: ¿A qué edad se receta? y antes esto, el portal Centros para el Control y prevención de Enfermedades, explica que “la cloroquina puede recetarse a adultos y niños de todas las edades. También pueden tomarla de manera segura las mujeres embarazadas y las madres que estén amamantando. Quiénes no pueden ingerir la cloroquina Tras lo anterior, otro factor que es de suma importancia subrayar y que también señala dicha página, es que “las personas que sufren de soriasis no deben tomar cloroquina”. De igual forma señala que la cloroquina es un medicamento “relativamente bien tolerada. Las reacciones adversas más comunes que se han reportado son dolor estomacal, náuseas, vómitos y dolor de cabeza”.

### test_query1474 · negative_test_query1474_00000 · PARTIAL

Windows 266252 / 841481 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_mhtrain2.jsonl` line 2775 passage 5

Shares acute coronary thrombolysis and concern over brain bleeding, with distinct timing and other clot indications.

Evaluation | Training
---|---
به طورکلی، کاربرد بالینی داروهای ترومبولیتیک اغلب شامل درمان فوریتی ترومبوز شریانهای کرونری می‌باشد. از این داروها در درمان آمبولی‌های متعدد ریوی (آمبولی ریه) نیز استفاده می‌شود. قبل از استفاده از این داروها خونریزی مغزی باید رد شود. اما استرپتوکیناز در درمان ترومبوز ورید عمقی و آمبولی ریه کاربرد دارد. همچنین در درمان ترومبوز شریانهای کرونر بعد از MI (سکته قلبی) و نیز در بازکردن انسداد کانالهای شریانی و وریدی مورد استفاده قرار می‌گیرد. | Thrombolytic therapy is indicated for the treatment of STEMI -- if it can begin within 12 hours of the onset of symptoms, and the person is eligible based on exclusion criteria, and a coronary angioplasty is not immediately available. Thrombolysis is most effective in the first 2 hours. After 12 hours, the risk of intracranial bleeding associated with thrombolytic therapy outweighs any benefit. Because irreversible injury occurs within 2 -- 4 hours of the infarction, there is a limited window of time available for reperfusion to work.

### test_query1475 · negative_test_query1475_00000 · PARTIAL

Windows 266260 / 577531 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15342 passage 7

Shares the angular degree split into 60 arcminutes and subdivided into arcseconds, with much added notation and history.

Evaluation | Training
---|---
همان گونه که می‌دانید معمولاً هر واحد دارای اجزایی می‌باشد. درجه نیز به عنوان یک واحد اندازه‌گیری دارای اجزایی می‌باشد که عبارتند از دقیقه و ثانیه.(این اجزا گاهی آرک دقیقه:Arc minute و آرک ثانیه:Arc second نیز گفته می‌شوند) هر دقیقه برابر است با یک شصتم درجه. | latitude and longitude), degree measurements may be written using decimal degrees. For example, 40.1875°, with the degree symbol behind the decimals. Alternatively, the traditional sexagesimal unit subdivisions can be used. One degree is divided into 60 minutes (of arc), and one minute into 60 seconds (of arc). Use of degrees-minutes-seconds is also called DMS notation. These subdivisions, also called the arcminute and arcsecond, are respectively represented as a single and double prime. For example, 40.1875° = 40° 11′ 15″, or using quotation mark characters as 40° 11&#x27; 15&quot;. Additional precision can be provided using decimals for the arcseconds component. The older system of thirds, fourths, etc., which continues the sexagesimal unit subdivision, was used by al-Kashi and other ancient astronomers, but is rarely used today. These subdivisions were denoted by writing the Roman numeral for the number of sixtieths in superscript: 1I for a &quot;prime&quot; (minute of arc), 1II for a second, 1III for a third, 1IV for a fourth, etc. Hence the modern symbols for the minute and second of

### test_query1475 · negative_test_query1475_00001 · PARTIAL

Windows 266261 / 577525 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15342 passage 1

Shares 400 grad or gon to the full circle, with other angular units and history.

Evaluation | Training
---|---
اگر محیط یک دایره را به ۴۰۰ قسمت مساوی تقسیم کنیم هر قسمت را یک گراد می‌گویند. به عبارت دیگر یک چهارصدم دوران کامل، زاویه‌ای به اندازه یک گراد پدیدمی‌آورد. گراد گاهی گون نیز گفته می‌شود. برای نمایش گراد از نماد «gr» استفاده می‌شود. لذا می‌توان گفت: | arc, and the word &quot;second&quot; also refer to this system. Alternative units In most mathematical work beyond practical geometry, angles are typically measured in radians rather than degrees. This is for a variety of reasons; for example, the trigonometric functions have simpler and more &quot;natural&quot; properties when their arguments are expressed in radians. These considerations outweigh the convenient divisibility of the number 360. One complete turn (360°) is equal to 2Pi&#124; radians, so 180° is equal to radians, or equivalently, the degree is a mathematical constant: 1° = . The turn (or revolution, full circle, full rotation, cycle) is used in technology and science. 1 turn = 360°. With the invention of the metric system, based on powers of ten, there was an attempt to replace degrees by decimal &quot;degrees&quot;These new and decimal &quot;degrees&quot; must not be confused with decimal degrees. called grad or gon, where the number in a right angle is equal to 100 gon with 400 gon in a full circle (1° gon). Although that idea was abandoned by Napoleon, grades continued to be used in several

### test_query1475 · negative_test_query1475_00001 · PARTIAL

Windows 266261 / 577526 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15342 passage 1

Shares grad or gon defined by 400 in a circle, with different symbol and applications.

Evaluation | Training
---|---
اگر محیط یک دایره را به ۴۰۰ قسمت مساوی تقسیم کنیم هر قسمت را یک گراد می‌گویند. به عبارت دیگر یک چهارصدم دوران کامل، زاویه‌ای به اندازه یک گراد پدیدمی‌آورد. گراد گاهی گون نیز گفته می‌شود. برای نمایش گراد از نماد «gr» استفاده می‌شود. لذا می‌توان گفت: | the number in a right angle is equal to 100 gon with 400 gon in a full circle (1° gon). Although that idea was abandoned by Napoleon, grades continued to be used in several fields and many scientific calculators support them. Decigrades were used with French artillery sights in World War I. An angular mil, which is most used in military applications, has at least three specific variants, ranging from to , each approximately equal to one milliradian.

### test_query1475 · negative_test_query1475_00007 · PARTIAL

Windows 266267 / 577532 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15342 passage 7

Shares radians as the standard unit in much mathematics and especially trigonometry, with English arc subdivision context.

Evaluation | Training
---|---
لازم به توضیح است که پر کاربردترین واحد اندازه‌گیری زاویه رادیان است که به ویژه در مثلثات، حساب، فیزیک کاربرد فراوان دارد. | ber of sixtieths in superscript: 1I for a &quot;prime&quot; (minute of arc), 1II for a second, 1III for a third, 1IV for a fourth, etc. Hence the modern symbols for the minute and second of arc, and the word &quot;second&quot; also refer to this system. Alternative units In most mathematical work beyond practical geometry, angles are typically measured in radians rather than degrees. This is for a variety of reasons; for example, the trigonom

### test_query1476 · negative_test_query1476_00004 · PARTIAL

Windows 266272 / 1274538 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 1749 passage 13

Shares early Spanish description, Italian occurrence and rough skin name, and a maize-heavy diet association, with distinct historical details.

Evaluation | Training
---|---
پلاگر برای نخستین بار در سال ۱۷۳۵ در اسپانیا توسط یک پزشک توصیف شد. این بیماری در شمال ایتالیا نیز بسیار شایع شد، و نام آن پوستِ زبر نهاده شد. از آن‌جا که پلاگر بیش‌تر در مناطقی که از ذرت به عنوان غذای اصلی استفاده می‌کردند شایع بود، سال‌ها گمان بر این بود که این گیاه حامل بیماری یا حاوی ماده‌ای سمی است. این اعتقاد بعدها که مشاهده شد پلاگر در میان مردم ساکن آمریکای مرکزی (که ذرت غذای اصلی آن‌ها بود) بسیار کم است، به کنار گذاشته شد. | foie, mal des montagnes, mal de miseria ou dermotraga, a été redécouverte plus tard en Italie, où elle a été appelée pellagre, de pelle agra (peau rugueuse). La description du mal de la rose dans son Historia Natural y Médica est à l’origine de sa renommée actuelle : il est considéré comme le premier épidémiologiste espagnol, grâce à son observation, son analyse et sa description de la maladie. Casal a correctement lié le mal de la rose à une alimentation déficiente, dont le principal composant était le maïs, qui était à l’époque l’aliment de base des paysans de la région.

### test_query1479 · negative_test_query1479_00000 · PARTIAL

Windows 266295 / 593984 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 16503 passage 6

Shares Eastern Polynesians first settling New Zealand and developing a distinct culture, with different island examples and dating evidence.

Evaluation | Training
---|---
فرهنگ‌های پلی‌نزی شرقی با جزایر کوچک و آب‌سنگ‌های مرجانی سازگاری دارند، به‌طور عمده با جزایر کوک، تاهیتی، توآموتوس، مارکز، هاوایی، جزیره ایستر و گروه‌های کوچکتر در اقیانوس آرام مرکزی. جزایر بزرگ نیوزیلند نخستین بار توسط پلی‌نزی‌های شرقی مسکونی شد که در آنجا فرهنگ خود را با محیطی غیرگرمسیری تطبیق دادند. | last major landmasses settled by humans. Radiocarbon dating, evidence of deforestation and mitochondrial DNA variability within Māori populations suggest New Zealand was first settled by Eastern Polynesians between 1250 and 1300, concluding a long series of voyages through the southern Pacific islands. Over the centuries that followed, these settlers developed a distinct culture

### test_query148 · negative_test_query148_00000 · PARTIAL

Windows 254216 / 1021006 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 5800 passage 10

Shares inherited impaired clotting, predominant occurrence in boys and a rate of one in 5,000–10,000, with separate factor types.

Evaluation | Training
---|---
هِموفیلی یا خون‌تَراوی دسته‌ای از بیماری‌های ارثی هستند که در آن‌ها توان بدن برای ایجاد لخته و انعقاد خون برای جلوگیری از خونریزی در صورت پاره شدن رگ مختل شده‌است. هموفیلی آ (هموفیلی نوع کلاسیک)(نقص فاکتور انعقادی هشت) شایعترین شکل این اختلال است و در یک نوزاد از هر ۵ تا ۱۰ هزار نوزاد پسر(به صورت نادر در دختران) دیده می‌شود. هموفیلی بی (هموفیلی کریسمس)(نقص فاکتور نه) در یک مورد از هر ۲۰ تا ۳۴ هزار نوزاد پسر مشاهده می‌شود. هموفیلی از دو کلمه همو به معنی خون و فیلیا به معنی دوست داشتن تشکیل شده. | Si te gusta andar en monopatín o practicar algún otro deporte, probablemente ya habrás comprobado en carne propia lo que son los moretones y las raspaduras en codos y rodillas. Pero para los chicos que padecen hemofilia, un trastorno de la coagulación muy poco frecuente, lo que podría parecer un corte o golpe sin importancia puede ser un verdadero problema. ¿Qué es la hemofilia? La hemofilia es una enfermedad que impide que la sangre coagule adecuadamente, lo que determina que las personas que la padecen sangran más de lo normal. Es un trastorno de origen genético, lo que significa que está provocado por una alteración genética que se hereda (es decir, se trasmite de padres a hijos) o que ocurre durante el desarrollo intrauterino (dentro del vientre materno). Una persona con hemofilia tiende a sangrar de forma excesiva. La hemofilia afecta prioritariamente a los chicos, aunque es muy poco frecuente: solo en torno a 1 de cada 5.000 a 10.000 chicos nace con este trastorno, que puede afectar a cualquier raza o nacionalidad. Cuando la mayoría de la gente se hace un corte,

### test_query148 · negative_test_query148_00000 · PARTIAL

Windows 254216 / 451716 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4470 passage 8

Shares hereditary coagulation-factor disorders, factor VIII in A and factor IX in Christmas disease, with separate prevalence and type C.

Evaluation | Training
---|---
هِموفیلی یا خون‌تَراوی دسته‌ای از بیماری‌های ارثی هستند که در آن‌ها توان بدن برای ایجاد لخته و انعقاد خون برای جلوگیری از خونریزی در صورت پاره شدن رگ مختل شده‌است. هموفیلی آ (هموفیلی نوع کلاسیک)(نقص فاکتور انعقادی هشت) شایعترین شکل این اختلال است و در یک نوزاد از هر ۵ تا ۱۰ هزار نوزاد پسر(به صورت نادر در دختران) دیده می‌شود. هموفیلی بی (هموفیلی کریسمس)(نقص فاکتور نه) در یک مورد از هر ۲۰ تا ۳۴ هزار نوزاد پسر مشاهده می‌شود. هموفیلی از دو کلمه همو به معنی خون و فیلیا به معنی دوست داشتن تشکیل شده. | ion factor disorders are the hemophilias. The three main forms are hemophilia A (factor VIII deficiency), hemophilia B (factor IX deficiency or &quot;Christmas disease&quot;) and hemophilia C (factor XI deficiency, mild bleeding tendency). Hemophilia A and B are X-linked recessive disorders, whereas Hemophilia C is a much more rare autosomal recessive disorder most commonly seen in Ashkenazi Jews. Von

### test_query148 · negative_test_query148_00000 · PARTIAL

Windows 254216 / 740755 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 6219 passage 6

Shares hemophilia B as rarer than A, caused by factor IX deficiency and called Christmas disease, with additional history and prevalence.

Evaluation | Training
---|---
هِموفیلی یا خون‌تَراوی دسته‌ای از بیماری‌های ارثی هستند که در آن‌ها توان بدن برای ایجاد لخته و انعقاد خون برای جلوگیری از خونریزی در صورت پاره شدن رگ مختل شده‌است. هموفیلی آ (هموفیلی نوع کلاسیک)(نقص فاکتور انعقادی هشت) شایعترین شکل این اختلال است و در یک نوزاد از هر ۵ تا ۱۰ هزار نوزاد پسر(به صورت نادر در دختران) دیده می‌شود. هموفیلی بی (هموفیلی کریسمس)(نقص فاکتور نه) در یک مورد از هر ۲۰ تا ۳۴ هزار نوزاد پسر مشاهده می‌شود. هموفیلی از دو کلمه همو به معنی خون و فیلیا به معنی دوست داشتن تشکیل شده. | Haemophilia B (or hemophilia B) is a blood clotting disorder caused by a mutation of the factor IX gene, leading to a deficiency of factor IX. It is the second-most common form of haemophilia, rarer than haemophilia A. Haemophilia B was first recognized as a different kind of haemophilia in 1952. It is sometimes called Christmas disease, named after Stephen Christmas, the first patient described with this disease. In addition, the first report of its identification was published in the Christmas edition of the &quot;British Medical Journal&quot;.

### test_query148 · negative_test_query148_00000 · PARTIAL

Windows 254216 / 534857 · Qwen rank 5 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12491 passage 6

Shares inherited delayed clotting and predominance in males, with separate factor deficiencies and explanation of X-linkage.

Evaluation | Training
---|---
هِموفیلی یا خون‌تَراوی دسته‌ای از بیماری‌های ارثی هستند که در آن‌ها توان بدن برای ایجاد لخته و انعقاد خون برای جلوگیری از خونریزی در صورت پاره شدن رگ مختل شده‌است. هموفیلی آ (هموفیلی نوع کلاسیک)(نقص فاکتور انعقادی هشت) شایعترین شکل این اختلال است و در یک نوزاد از هر ۵ تا ۱۰ هزار نوزاد پسر(به صورت نادر در دختران) دیده می‌شود. هموفیلی بی (هموفیلی کریسمس)(نقص فاکتور نه) در یک مورد از هر ۲۰ تا ۳۴ هزار نوزاد پسر مشاهده می‌شود. هموفیلی از دو کلمه همو به معنی خون و فیلیا به معنی دوست داشتن تشکیل شده. | is a deficiency of color vision. The most usual cause is a fault in the development of one or more sets of retinal cones that perceive color in light and transmit that information to the optic nerve. This type of color blindness is usually a sex-linked condition. The genes that produce photopigments are carried on the X chromosome; if some of these genes are missing or damaged, color blindness will be expressed in males with a higher probability than in females because males only have one X chromosome. &#42; Hemophilia refers to a group of bleeding disorders in which it takes a long time for the blood to clot. This is referred to as X-Linked recessive. [http://www.ncbi.nlm.nih.gov/pubmedhealth/PMH0001564/ Hemophilia - National Library of Medicine - PubMed Health] Hemophilia is much more common in males than females because males are hemizygous. They only have one copy of the gene in question and therefore express the trait when they inherit one mutant allele. In contrast, a female must inherit two mutant alleles, a less frequent event since the mutant allele is rare in the population.

### test_query148 · negative_test_query148_00001 · PARTIAL

Windows 254217 / 451716 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4470 passage 8

Shares classical hemophilia A as factor VIII deficiency and X-linked inheritance, with separate prevalence and other forms.

Evaluation | Training
---|---
این بیماری که تقریباً به‌طور انحصاری در افراد مذکر بوجود می‌آید، در ۸۵٪ موارد ناشی از کمبود فاکتور VIII است که به آن هموفیلی نوع A یا هموفیلی کلاسیک می‌گویند. | ion factor disorders are the hemophilias. The three main forms are hemophilia A (factor VIII deficiency), hemophilia B (factor IX deficiency or &quot;Christmas disease&quot;) and hemophilia C (factor XI deficiency, mild bleeding tendency). Hemophilia A and B are X-linked recessive disorders, whereas Hemophilia C is a much more rare autosomal recessive disorder most commonly seen in Ashkenazi Jews. Von

### test_query148 · negative_test_query148_00002 · PARTIAL

Windows 254218 / 740755 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 6219 passage 6

Shares F9 mutations in hemophilia B and B being rarer than A, with conflicting factor detail and separate discovery history.

Evaluation | Training
---|---
هموفیلی A و B اختلالات انعقادی وابسته به کروموزوم جنسی هستند که به ترتیب بر اثر جهشهایی در ژن‌های F۸C و F۹ ایجاد می‌شوند. جهش‌های F۸C موجب کمبود یا اختلال عملکرد عامل انعقادی ۸ (فاکتور هشت)و جهش‌های ژن F۹ باعث کمبود یا اختلال عملکرد عامل انعقادی ۱۱ می‌شوند. هموفیلی نوعی اختلال در تمام نژادها و بدون ترجیح نژادی است. میزان شیوع هموفیلی A از هموفیلی B بیشتر است. هموفیلی نوع C یک نوع اختلال ژنتیکی اتوزومال است که به علت کمبود فاکتور یازده خونی می‌باشد. | Haemophilia B (or hemophilia B) is a blood clotting disorder caused by a mutation of the factor IX gene, leading to a deficiency of factor IX. It is the second-most common form of haemophilia, rarer than haemophilia A. Haemophilia B was first recognized as a different kind of haemophilia in 1952. It is sometimes called Christmas disease, named after Stephen Christmas, the first patient described with this disease. In addition, the first report of its identification was published in the Christmas edition of the &quot;British Medical Journal&quot;.

### test_query148 · negative_test_query148_00002 · PARTIAL

Windows 254218 / 451722 · Qwen rank 5 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4470 passage 12

Shares X-linked hemophilia A and B and autosomal factor XI deficiency in C, with separate other bleeding disorders and genetics.

Evaluation | Training
---|---
هموفیلی A و B اختلالات انعقادی وابسته به کروموزوم جنسی هستند که به ترتیب بر اثر جهشهایی در ژن‌های F۸C و F۹ ایجاد می‌شوند. جهش‌های F۸C موجب کمبود یا اختلال عملکرد عامل انعقادی ۸ (فاکتور هشت)و جهش‌های ژن F۹ باعث کمبود یا اختلال عملکرد عامل انعقادی ۱۱ می‌شوند. هموفیلی نوعی اختلال در تمام نژادها و بدون ترجیح نژادی است. میزان شیوع هموفیلی A از هموفیلی B بیشتر است. هموفیلی نوع C یک نوع اختلال ژنتیکی اتوزومال است که به علت کمبود فاکتور یازده خونی می‌باشد. | XI deficiency, mild bleeding tendency). Hemophilia A and B are X-linked recessive disorders, whereas Hemophilia C is a much more rare autosomal recessive disorder most commonly seen in Ashkenazi Jews. Von Willebrand disease (which behaves more like a platelet disorder except in severe cases), is the most common hereditary bleeding disorder and is characterized as being inherited autosomal recessive or dominant. In this disease, there is a defect in von Willebrand factor (vWF), which mediates the binding of glycoprotein Ib (GPIb) to collagen. This binding helps mediate the activation of platelets and formation of primary hemostasis. Bernard-Soulier syndrome is a defect or deficiency in GPIb. GPIb, the receptor for vWF, can be defective and lead to lack of primary clot formation (primary hemostasis) and increased bleeding tendency. This is an autosomal recessive inherited disorder. Thrombasthenia of Glanzmann and Naegeli (Glanzmann thrombasthenia) is extremely rare. It is characterized by a defect in GPIIb/IIIa fibrinogen receptor complex. When GPIIb/IIIa receptor is

### test_query148 · negative_test_query148_00003 · PARTIAL

Windows 254219 / 451716 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train2.jsonl` line 4470 passage 8

Shares factor VIII deficiency defining hemophilia A and X-linked recessive inheritance, with conflicting presentation of factor XI.

Evaluation | Training
---|---
این بیماری از طریق مادر به پسرانش منتقل شده و مردان نمی‌توانند بیماری را به پسرانشان منتقل کنند. هموفیلی در ۸۵ درصد موارد ناشی از کمبود فاکتور انعقاد خون شماره ۸ است و این نوع هموفیلی موسوم به هموفیلی A یا هموفیلی کلاسیک است. در ۱۵ درصد دیگر بیماران هموفیلیک، تمایل به خونریزی بر اثر کمبود فاکتور انعقادی ۱۱ بوجود می‌آید. هر دوی این فاکتورها به‌طور ژنتیکی از طریق کروموزوم X به صورت یک خاصیت مغلوب انتقال می‌یابند. | ion factor disorders are the hemophilias. The three main forms are hemophilia A (factor VIII deficiency), hemophilia B (factor IX deficiency or &quot;Christmas disease&quot;) and hemophilia C (factor XI deficiency, mild bleeding tendency). Hemophilia A and B are X-linked recessive disorders, whereas Hemophilia C is a much more rare autosomal recessive disorder most commonly seen in Ashkenazi Jews. Von

### test_query148 · negative_test_query148_00003 · PARTIAL

Windows 254219 / 1021006 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 5800 passage 10

Shares inherited hemophilia causing bleeding and occurring mainly in boys, with separate clotting factors and examples.

Evaluation | Training
---|---
این بیماری از طریق مادر به پسرانش منتقل شده و مردان نمی‌توانند بیماری را به پسرانشان منتقل کنند. هموفیلی در ۸۵ درصد موارد ناشی از کمبود فاکتور انعقاد خون شماره ۸ است و این نوع هموفیلی موسوم به هموفیلی A یا هموفیلی کلاسیک است. در ۱۵ درصد دیگر بیماران هموفیلیک، تمایل به خونریزی بر اثر کمبود فاکتور انعقادی ۱۱ بوجود می‌آید. هر دوی این فاکتورها به‌طور ژنتیکی از طریق کروموزوم X به صورت یک خاصیت مغلوب انتقال می‌یابند. | Si te gusta andar en monopatín o practicar algún otro deporte, probablemente ya habrás comprobado en carne propia lo que son los moretones y las raspaduras en codos y rodillas. Pero para los chicos que padecen hemofilia, un trastorno de la coagulación muy poco frecuente, lo que podría parecer un corte o golpe sin importancia puede ser un verdadero problema. ¿Qué es la hemofilia? La hemofilia es una enfermedad que impide que la sangre coagule adecuadamente, lo que determina que las personas que la padecen sangran más de lo normal. Es un trastorno de origen genético, lo que significa que está provocado por una alteración genética que se hereda (es decir, se trasmite de padres a hijos) o que ocurre durante el desarrollo intrauterino (dentro del vientre materno). Una persona con hemofilia tiende a sangrar de forma excesiva. La hemofilia afecta prioritariamente a los chicos, aunque es muy poco frecuente: solo en torno a 1 de cada 5.000 a 10.000 chicos nace con este trastorno, que puede afectar a cualquier raza o nacionalidad. Cuando la mayoría de la gente se hace un corte,

### test_query148 · negative_test_query148_00003 · PARTIAL

Windows 254219 / 534857 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12491 passage 6

Shares X-linked recessive inheritance and predominance in males, with separate factor types and color vision examples.

Evaluation | Training
---|---
این بیماری از طریق مادر به پسرانش منتقل شده و مردان نمی‌توانند بیماری را به پسرانشان منتقل کنند. هموفیلی در ۸۵ درصد موارد ناشی از کمبود فاکتور انعقاد خون شماره ۸ است و این نوع هموفیلی موسوم به هموفیلی A یا هموفیلی کلاسیک است. در ۱۵ درصد دیگر بیماران هموفیلیک، تمایل به خونریزی بر اثر کمبود فاکتور انعقادی ۱۱ بوجود می‌آید. هر دوی این فاکتورها به‌طور ژنتیکی از طریق کروموزوم X به صورت یک خاصیت مغلوب انتقال می‌یابند. | is a deficiency of color vision. The most usual cause is a fault in the development of one or more sets of retinal cones that perceive color in light and transmit that information to the optic nerve. This type of color blindness is usually a sex-linked condition. The genes that produce photopigments are carried on the X chromosome; if some of these genes are missing or damaged, color blindness will be expressed in males with a higher probability than in females because males only have one X chromosome. &#42; Hemophilia refers to a group of bleeding disorders in which it takes a long time for the blood to clot. This is referred to as X-Linked recessive. [http://www.ncbi.nlm.nih.gov/pubmedhealth/PMH0001564/ Hemophilia - National Library of Medicine - PubMed Health] Hemophilia is much more common in males than females because males are hemizygous. They only have one copy of the gene in question and therefore express the trait when they inherit one mutant allele. In contrast, a female must inherit two mutant alleles, a less frequent event since the mutant allele is rare in the population.

### test_query1480 · negative_test_query1480_00004 · PARTIAL

Windows 266310 / 1441716 · Qwen rank 2 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 51572 passage 11

Shares 1916 Hashemite revolt against Ottoman forces, fall of Mecca before Taif and Hussein&#x27;s connection, with distinct siege details.

Evaluation | Training
---|---
پیش از شورش اعراب، احمد بیگ فرمانده نیروهای عثمانی در طائف بود. او نیرویی متشکل از ۳۰۰۰ سرباز و ۱۰ عراده توپخانه کوهستانی را در اختیار خود داشت. غالب پاشا والی حجاز نیز در این شهر حضور داشت. در سال ۱۹۱۶، هاشمیان شورش خود را علیه امپراتوری عثمانی در مکه در ماه ژوئن آغاز کردند. آن شهر سقوط کرده بود و سپس در ماه ژوئیه عبدالله، پسر بزرگ رهبر هاشمی و شریف مکه حسین بن علی، با هفتاد نفر به طائف آمد. در حالی که فعالیت‌های او در این منطقه سوء ظن احمد بیگ را برانگیخت، غالب پاشا نیروی آنها را بسیار اندک دانسته و به آن بی‌توجه بود. عبدالله مخفیانه ارتش خود را به ۵۰۰۰ نفر رساند. سپس سیم‌های تلگراف شهر را قطع کرد و حمله | The Battle of Taif was fought between Ottoman forces and Syed Hussien bin Ali Sharif of Mecca in 1916. The Ottoman Army was in Taif, with Syed&#x27;s forces besieging the city and after many weeks siege and fiercest struggle Syed&#x27;s forces were able to capture the Taif. After the fall of Mecca in July 1916 the fall of Taif was a major blow for Turks who were fighting in First World War against Britain. The British helped Syed Hussein&#x27;s bin Ali&#x27;s Forces by providing them with guns.

### test_query1480 · negative_test_query1480_00005 · PARTIAL

Windows 266313 / 413684 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2550 passage 0

Shares Ibn Saud unifying regions including Hejaz into Saudi Arabia in 1932, with different border treaty and regional information.

Evaluation | Training
---|---
عنوان پادشاه جدید حجاز شناخته شد. طائف بخشی از پادشاهی حجاز باقی ماند تا اینکه عبدالعزیز آل سعود دو پادشاهی خود را متحد کرد و آنها را در پادشاهی عربستان سعودی در سال ۱۹۳۲ تحکیم کرد. در سال ۱۹۳۴ قراردادی در اینجا امضا شد که خطوط مرزی بین یمن و پادشاهی سعودی را تعیین کرد. خود پادشاه نیز بعداً در تاریخ ۹ نوامبر ۱۹۵۳ در طائف مرد. | ormerly consisted of four distinct regions: Hejaz, Najd, and parts of Eastern Arabia (Al-Ahsa) and Southern Arabia (&#x27;Asir). The Kingdom of Saudi Arabia was founded in 1932 by Ibn Saud. He united the four regions into

### test_query1481 · negative_test_query1481_00001 · PARTIAL

Windows 266318 / 388547 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 431 passage 14

Shares iPhone 7&#x27;s 4.7-inch brighter display and A10 64-bit performance/efficiency architecture, with differences in core count and features.

Evaluation | Training
---|---
آیفون ۷ و ۷ پلاس از نظر طراحی کاملاً شبیه به نسل‌های گذشته خود هستند و تغییرات بسیار کمی در آن‌ها قابل مشاهده است. آیفون ۷ از یک صفحه نمایش ۴٫۷ اینچی رتینا بهره می‌برد. پنل جدید به کار رفته در این محصول چیزی حدود ۲۵ درصد روشن‌تر از نسل گذشته خود است. خبری از پورت هدفون‌نیز بر روی این گوشی نیست اما برای نخستین بار بلندگوهایی استریو بر روی این محصول به کار گرفته شده. یکی از بخش‌های سخت‌افزاری ارتقاء یافته در هفتمین نسل از آیفون‌های اپل، استفاده از تراشه‌های A10 Fusion است. به‌طور معمول اپل نامی از سازنده اصلی آن نبرده اما عنوان کرده که این تراشه حاوی ساختاری ۶۴ بیتی، ۴ هسته ضعیف همراه با دو هسته قدرتمند است | iPhone 7 uses the Apple A10 Fusion 64 - bit system - on - chip, which consists of two low - power cores and two high - power cores (only two cores are used at any point in time). The A10 chip also features a hexa - core graphics chip capable of ``console - level gaming &#x27;&#x27;. As with prior models, iPhone 7 is available in two sizes: one with a 4.7 - inch screen, and a`` Plus&#x27;&#x27; variant with a 5.5 - inch screen. The displays have identical sizes and resolutions to iPhone 6S, but with a wider color gamut and increased brightness. The screen - to - body ratio is about ~ 66% and ~ 68% for the 7 and 7 Plus, respectively.

### test_query1481 · negative_test_query1481_00001 · PARTIAL

Windows 266319 / 388547 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 431 passage 14

Shares a 64-bit chip, two powerful cores and a 4.7-inch version, with different efficiency core count and camera or display details.

Evaluation | Training
---|---
آن نبرده اما عنوان کرده که این تراشه حاوی ساختاری ۶۴ بیتی، ۴ هسته ضعیف همراه با دو هسته قدرتمند است تا عمر باتری این گوشی هوشمند افزایش یابد. یکی از جذابیت‌های نسخه ۴٫۷ اینچی آیفون ۷، دوربینی با دیافراگم f/1.8 همراه با یک لنز ۱۲ مگاپیکسلی و سیستم لرزش گیر نوری است که این محصول را دیوایسی جذاب برای عکاسی در شرایط نوری کم تبدیل کرده‌است. | iPhone 7 uses the Apple A10 Fusion 64 - bit system - on - chip, which consists of two low - power cores and two high - power cores (only two cores are used at any point in time). The A10 chip also features a hexa - core graphics chip capable of ``console - level gaming &#x27;&#x27;. As with prior models, iPhone 7 is available in two sizes: one with a 4.7 - inch screen, and a`` Plus&#x27;&#x27; variant with a 5.5 - inch screen. The displays have identical sizes and resolutions to iPhone 6S, but with a wider color gamut and increased brightness. The screen - to - body ratio is about ~ 66% and ~ 68% for the 7 and 7 Plus, respectively.

### test_query1481 · negative_test_query1481_00001 · PARTIAL

Windows 266318 / 949281 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 1558 passage 12

Shares near-identical design, removal of headphone jack and adoption of A10 Fusion with high-performance cores, with different display and body details.

Evaluation | Training
---|---
آیفون ۷ و ۷ پلاس از نظر طراحی کاملاً شبیه به نسل‌های گذشته خود هستند و تغییرات بسیار کمی در آن‌ها قابل مشاهده است. آیفون ۷ از یک صفحه نمایش ۴٫۷ اینچی رتینا بهره می‌برد. پنل جدید به کار رفته در این محصول چیزی حدود ۲۵ درصد روشن‌تر از نسل گذشته خود است. خبری از پورت هدفون‌نیز بر روی این گوشی نیست اما برای نخستین بار بلندگوهایی استریو بر روی این محصول به کار گرفته شده. یکی از بخش‌های سخت‌افزاری ارتقاء یافته در هفتمین نسل از آیفون‌های اپل، استفاده از تراشه‌های A10 Fusion است. به‌طور معمول اپل نامی از سازنده اصلی آن نبرده اما عنوان کرده که این تراشه حاوی ساختاری ۶۴ بیتی، ۴ هسته ضعیف همراه با دو هسته قدرتمند است | Ayer Apple de la mano de Tim Cook y algunos de sus directivos más carismáticos dieron a conocer el que va a ser el nuevo buque insignia de la manzana mordida para este curso 2016/17. Siguiendo con la costumbre, el nombre elegido para este modelo ha sido iPhone 7 como era de esperar. El diseño de este nuevo iPhone 7 se mantiene prácticamente idéntico al del iPhone 6 y 6s, con algunas diferencias como la colocación de las antenas, la ausencia del puerto jack, del que hablaré más adelante, y la “joroba” de la cámara, que aunque sigue existiendo en este nueva generación no es tan abultada. Además de estás diferencias estéticas, el iPhone 7 estrena dos nuevos colores: negro mate y negro brillante. Siendo este último el que más miradas a acaparado por su efecto espejo que recuerda al iPhone 4S y su cristal trasero Dejando a un lado el exterior del iPhone 7, nos metemos en sus tripas para conocer cuales son sus novedades. Lo primero es el nuevo procesador A10 Fusion que a diferencia de sus predecesores, estrena cuatro núcleos, dos de alto rendimiento y dos de alta

### test_query1481 · negative_test_query1481_00001 · PARTIAL

Windows 266318 / 1007561 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 4926 passage 8

Shares A10 Fusion, 64-bit design and two high-performance cores in iPhone 7 and 7 Plus, with distinct extra features and quoted comments.

Evaluation | Training
---|---
آیفون ۷ و ۷ پلاس از نظر طراحی کاملاً شبیه به نسل‌های گذشته خود هستند و تغییرات بسیار کمی در آن‌ها قابل مشاهده است. آیفون ۷ از یک صفحه نمایش ۴٫۷ اینچی رتینا بهره می‌برد. پنل جدید به کار رفته در این محصول چیزی حدود ۲۵ درصد روشن‌تر از نسل گذشته خود است. خبری از پورت هدفون‌نیز بر روی این گوشی نیست اما برای نخستین بار بلندگوهایی استریو بر روی این محصول به کار گرفته شده. یکی از بخش‌های سخت‌افزاری ارتقاء یافته در هفتمین نسل از آیفون‌های اپل، استفاده از تراشه‌های A10 Fusion است. به‌طور معمول اپل نامی از سازنده اصلی آن نبرده اما عنوان کرده که این تراشه حاوی ساختاری ۶۴ بیتی، ۴ هسته ضعیف همراه با دو هسته قدرتمند است | équipait le tout premier iPhone. « De génération en génération, Apple a toujours proposé le smartphone le plus rapide », a déclaré le vice-président senior du marketing d&#x27;Apple lors du lancement de l&#x27;Apple iPhone 7 hier à San Francisco. « Et, c’est encore le cas aujourd’hui », a-t-il ajouté. « Mais la puce que nous avons intégrée à l&#x27;iPhone 7 et à l’iPhone 7 Plus dépasse tout ce que nous avons fait jusqu’ici ». Comme l’explique Phil Schiller, la puce A10 Fusion de prochaine génération d&#x27;Apple est une puce 64-bits quatre cœurs comportant plus de 3,3 millions de transistors. De plus, les cœurs sont répartis de telle sorte que « deux cœurs sont axés sur la performance optimale et deux autres sur le rendement optimal », a-t-il précisé.

### test_query1481 · negative_test_query1481_00001 · PARTIAL

Windows 266318 / 798505 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 14171 passage 3

Shares A10 Fusion debut in iPhone 7 and 7 Plus and 64-bit architecture, with distinct screen and manufacturing or performance details.

Evaluation | Training
---|---
آیفون ۷ و ۷ پلاس از نظر طراحی کاملاً شبیه به نسل‌های گذشته خود هستند و تغییرات بسیار کمی در آن‌ها قابل مشاهده است. آیفون ۷ از یک صفحه نمایش ۴٫۷ اینچی رتینا بهره می‌برد. پنل جدید به کار رفته در این محصول چیزی حدود ۲۵ درصد روشن‌تر از نسل گذشته خود است. خبری از پورت هدفون‌نیز بر روی این گوشی نیست اما برای نخستین بار بلندگوهایی استریو بر روی این محصول به کار گرفته شده. یکی از بخش‌های سخت‌افزاری ارتقاء یافته در هفتمین نسل از آیفون‌های اپل، استفاده از تراشه‌های A10 Fusion است. به‌طور معمول اپل نامی از سازنده اصلی آن نبرده اما عنوان کرده که این تراشه حاوی ساختاری ۶۴ بیتی، ۴ هسته ضعیف همراه با دو هسته قدرتمند است | The Apple A10 Fusion is a 64-bit ARM-based system on a chip (SoC), designed by Apple Inc. and manufactured by TSMC. It first appeared in the iPhone 7 and 7 Plus which were introduced on September 7, 2016. The A10 is the first Apple-designed quad-core SoC, with two high-performance cores and two energy-efficient cores. Apple states that it has 40% greater CPU performance and 50% greater graphics performance compared to its predecessor, the Apple A9.

### test_query1481 · negative_test_query1481_00002 · PARTIAL

Windows 266320 / 388451 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 418 passage 8

Shares Apple unveiling the iPhone 7 Plus at Bill Graham Civic Auditorium in San Francisco, with separate specifications and release details.

Evaluation | Training
---|---
اپل در تالار اجتماعات «بیل گراهام» واقع شده در شهر سان فرانسیسکوی ایالت کالیفرنیا از آیفون ۷ پلاس رونمایی کرد. آیفون ۷ پلاس دارای دو لنز دوربین است که هر دو دارای کیفیتی ۱۲ مگاپیکسلی هستند. این آیفون از زوم اپتیکال تا دو برابر و زوم دیجیتالی تا ۴ برابر را پشتیبانی می‌کند. همچنین این گوشی با دارای بودن گواهینامهٔ IP 67، در برابر آب و گرد و غبار محافظ است. این گوشی نیز مانند آیفون ۷ از تراشهٔ A10 Fusion قدرت می‌گیرد و جک هدفون از آن حذف شده‌است. | iPhone 7 and iPhone 7 Plus are smartphones designed, developed, and marketed by Apple Inc. They were announced on September 7, 2016, at the Bill Graham Civic Auditorium in San Francisco by Apple CEO Tim Cook, and were released on September 16, 2016, succeeding the iPhone 6S and iPhone 6S Plus as the flagship devices in the iPhone series. Apple also released the iPhone 7 and 7 Plus in numerous countries worldwide throughout September and October 2016. They will be succeeded as flagship devices by the iPhone 8 and iPhone 8 Plus on September 22, 2017 and the iPhone X on November 3, 2017.

### test_query1481 · negative_test_query1481_00002 · PARTIAL

Windows 266320 / 1292412 · Qwen rank 4 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 5726 passage 11

Shares IP67 and A10 Fusion across models of the iPhone 7 line, with different camera, storage and other specifics.

Evaluation | Training
---|---
اپل در تالار اجتماعات «بیل گراهام» واقع شده در شهر سان فرانسیسکوی ایالت کالیفرنیا از آیفون ۷ پلاس رونمایی کرد. آیفون ۷ پلاس دارای دو لنز دوربین است که هر دو دارای کیفیتی ۱۲ مگاپیکسلی هستند. این آیفون از زوم اپتیکال تا دو برابر و زوم دیجیتالی تا ۴ برابر را پشتیبانی می‌کند. همچنین این گوشی با دارای بودن گواهینامهٔ IP 67، در برابر آب و گرد و غبار محافظ است. این گوشی نیز مانند آیفون ۷ از تراشهٔ A10 Fusion قدرت می‌گیرد و جک هدفون از آن حذف شده‌است. | 12 Octobre 2019 Le Apple iPhone ancien Best Seller et fer de lance de la marque à la pomme est sans doute l&#x27;un des meilleurs téléphones portables de sa génération. &quot;Avec le Numéro 7&quot;, le constructeur californien introduit de nouvelles innovations et des capacités e stockage plus importantes en comparaison avec la génération précédente. L&#x27;iPhone 7 est une évolution remarquable et non négligeable. En effet, le Smartphone embarque tout un lot de nouveautés à commencer par la certification IP67 qui en fait un appareil résistant à l&#x27;eau et à la poussière. On retrouve également un nouveau processeur (A10 Fusion) 50% plus performant, un module photo plus grand avec intégration d&#x27;un stabilisateur optique, un bouton home géré par le moteur haptique sans oublier un superbe écran Retina HD 3D Touch et le passage de la mémoire RAM à 2Go. Avec son design épuré et ses fonctionnalités améliorées, l&#x27;iPhone 7 plaira à tous les néophytes de la marque Apple qui pourrons désormais faire l&#x27;acquisition de l&#x27;appareil à un prix très accessible grâce aux offres

### test_query1481 · negative_test_query1481_00003 · PARTIAL

Windows 266321 / 772902 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 10487 passage 7

Shares Apple announcing iPhone 8, 8 Plus and X together in September 2017 at Steve Jobs Theater, with distinct other information.

Evaluation | Training
---|---
در سپتامبر سال ۲۰۱۷ و در سالنی که به نام استیو جابز شاخته شده، اپل از سه گوشی سری ایکس به نام‌های آیفون ۸، آیفون ۸ پلاس و آیفون ۱۰ رونمایی کرد. آیفون ۸ از صفحه نمایش ۴٫۷ اینچی با رزولوشن استاندارد ۱۶:۹ بهره می‌برد. درست مانند چیزی که در آیفون ۷ شاهد آن بودیم و تاچ آی دی این گوشی در قاب جلویی و پایین صفحه نمایش قرار دارد. تنها تفاوت ظاهری آیفون ۸ با نسل‌های قبلی خود در این است که قاب پشتی گوشی جدید اپل از یک محافظ شیشه‌ای در پشت بهره می‌برد. آیفون ۸ نیز مانند نسل قبلی خود فاقد جک ۳٫۵ میلی‌متری هدفون است. اپل در این گوشی از تراشهٔ A11 استفاده کرده که دارای ۶ هسته پردازشی است، این پردازنده به صورتی طراحی شده که | iPhone 8 and iPhone 8 Plus are smartphones designed, developed, and marketed by Apple Inc. They were announced on September 12, 2017, alongside the higher-end iPhone X at the Steve Jobs Theater in the Apple Park campus by Apple CEO Tim Cook, succeeding the iPhone 7 and iPhone 7 Plus. They were released on September 22, 2017.

### test_query1481 · negative_test_query1481_00003 · PARTIAL

Windows 266322 / 772896 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 10487 passage 2

Shares A11&#x27;s two high-performance and four efficiency cores, with different device specs and processor performance comparisons.

Evaluation | Training
---|---
ر این گوشی از تراشهٔ A11 استفاده کرده که دارای ۶ هسته پردازشی است، این پردازنده به صورتی طراحی شده که کمترین مصرف انرژی را داشته باشد. تراشهٔ A11 چهار هسته کم مصرف با نام Mistral و ۲ هسته پر قدرت با نام Monsoon را شامل می‌شود. آیفون ۸ از ۲ گیگابایت رم بهره می‌برد و در دو نسخه با حافظه داخلی ۶۴ و ۲۵۶ گیگابایت به بازار عرضه شد. همچنین آیفون ۸ از شارژ بی‌سیم پشتیبانی می‌کند. | The Apple A11 Bionic is a 64-bit ARM-based system on a chip (SoC), designed by Apple Inc. and manufactured by TSMC. It first appeared in the iPhone 8, iPhone 8 Plus, and iPhone X which were introduced on September 12, 2017. It has two high-performance cores which are 25% faster than the Apple A10 and four high-efficiency cores which are up to 70% faster than the energy-efficient cores in the A10.

### test_query1481 · negative_test_query1481_00003 · PARTIAL

Windows 266321 / 392331 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 1128 passage 9

Shares Apple unveiling iPhone 8, 8 Plus and X at the Steve Jobs Theater in September 2017, with separate hardware and release details.

Evaluation | Training
---|---
در سپتامبر سال ۲۰۱۷ و در سالنی که به نام استیو جابز شاخته شده، اپل از سه گوشی سری ایکس به نام‌های آیفون ۸، آیفون ۸ پلاس و آیفون ۱۰ رونمایی کرد. آیفون ۸ از صفحه نمایش ۴٫۷ اینچی با رزولوشن استاندارد ۱۶:۹ بهره می‌برد. درست مانند چیزی که در آیفون ۷ شاهد آن بودیم و تاچ آی دی این گوشی در قاب جلویی و پایین صفحه نمایش قرار دارد. تنها تفاوت ظاهری آیفون ۸ با نسل‌های قبلی خود در این است که قاب پشتی گوشی جدید اپل از یک محافظ شیشه‌ای در پشت بهره می‌برد. آیفون ۸ نیز مانند نسل قبلی خود فاقد جک ۳٫۵ میلی‌متری هدفون است. اپل در این گوشی از تراشهٔ A11 استفاده کرده که دارای ۶ هسته پردازشی است، این پردازنده به صورتی طراحی شده که | iPhone 8 and iPhone 8 Plus are smartphones designed, developed, and marketed by Apple Inc. They were announced on September 12, 2017, alongside the higher - end iPhone X, at the Steve Jobs Theater in the Apple Park campus, and were released on September 22, 2017, succeeding iPhone 7 and iPhone 7 Plus.

### test_query1481 · negative_test_query1481_00003 · PARTIAL

Windows 266321 / 772896 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 10487 passage 2

Shares the three devices&#x27; introduction in September 2017 and six-core A11, with different launch and chip details.

Evaluation | Training
---|---
در سپتامبر سال ۲۰۱۷ و در سالنی که به نام استیو جابز شاخته شده، اپل از سه گوشی سری ایکس به نام‌های آیفون ۸، آیفون ۸ پلاس و آیفون ۱۰ رونمایی کرد. آیفون ۸ از صفحه نمایش ۴٫۷ اینچی با رزولوشن استاندارد ۱۶:۹ بهره می‌برد. درست مانند چیزی که در آیفون ۷ شاهد آن بودیم و تاچ آی دی این گوشی در قاب جلویی و پایین صفحه نمایش قرار دارد. تنها تفاوت ظاهری آیفون ۸ با نسل‌های قبلی خود در این است که قاب پشتی گوشی جدید اپل از یک محافظ شیشه‌ای در پشت بهره می‌برد. آیفون ۸ نیز مانند نسل قبلی خود فاقد جک ۳٫۵ میلی‌متری هدفون است. اپل در این گوشی از تراشهٔ A11 استفاده کرده که دارای ۶ هسته پردازشی است، این پردازنده به صورتی طراحی شده که | The Apple A11 Bionic is a 64-bit ARM-based system on a chip (SoC), designed by Apple Inc. and manufactured by TSMC. It first appeared in the iPhone 8, iPhone 8 Plus, and iPhone X which were introduced on September 12, 2017. It has two high-performance cores which are 25% faster than the Apple A10 and four high-efficiency cores which are up to 70% faster than the energy-efficient cores in the A10.

### test_query1481 · negative_test_query1481_00004 · PARTIAL

Windows 266323 / 392333 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 1128 passage 14

Shares iPhone X launched in September 2017 to mark ten years and pronounced iPhone Ten, with different design and release details.

Evaluation | Training
---|---
در سپتامبر سال ۲۰۱۷ و در دهمین سالگرد معرفی اولین گوشی آیفون، اپل سری آیفون ایکس (iPhone X) را معرفی کرد، که شامل آیفون XR,X,XS maxو، XS می‌شود، البته اپل در مراسم معرفی این دستگاه از نام آیفون ۱۰ نیز استفاده کرد. آیفون ۱۰ یک محصول کاملاً جدید و نوآورانه محسوب می‌شود. اپل در آیفون ایکس، سبک طراحی سنتی خود را تغییر داده و چندین و چند قابلیت ویژه و کاملاً جدید را نیز به این گوشی اضافه کرده‌است. بدنه دستگاه از یک قاب فولادی و شیشه تقویت شده ساخته شده و قسمت پشتی که دوربین در آن تعبیه شده کمی برآمده‌است. استفاده از شیشه به جای فلز در پشت گوشی باعث شده تا امکان شارژ بدون سیم Qi نیز در آیفون ۱۰ وجود داشته باشد. صفحه نمایش | iPhone X (``X &#x27;&#x27;pronounced`` ten&#x27;&#x27; / tɛn /) is a smartphone designed, developed, and marketed by Apple Inc. It was announced on September 12, 2017, alongside the iPhone 8 and iPhone 8 Plus at the Steve Jobs Theater in the Apple Park campus. The phone was released on November 3, 2017. This device marks the iPhone series&#x27; tenth anniversary, with ``X &#x27;&#x27;being the symbol for`` ten&#x27;&#x27; in Roman numerals.

### test_query1481 · negative_test_query1481_00004 · PARTIAL

Windows 266326 / 924767 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 427 passage 0

Shares iPhone X as Apple&#x27;s most expensive phone to date and a US price of $999, with separate price tiers and features.

Evaluation | Training
---|---
ل به ترتیب قیمت ۹۹۹ و ۱۱۴۹ دلار برای این گوشی در نظر گرفته، به همین دلیل آیفون ۱۰ گرانترین گوشی عرضه شده اپل تا این تاریخ است. | Todos hemos alucinado con el iPhone X. O por lo menos, no ha dejado indiferente a nadie. Bien sea por su pantalla, por su reconocimiento facial o por las posibilidades de la cámara frontal, el equipo ha supuesto un gran salto en el catálogo de Apple. Ahora bien, quizá lo que más ha destacado ha sido el dinero que se deberá desembolsar por adquirir el teléfono. Efectivamente, el precio del iPhone X es de los que hace replantearte su compra. Porque estamos, ya no sólo ante el iPhone más caro de la historia, sino ante el smartphone más caro del momento. Excluyendo los pocos equipos con versiones de lujo que incluyen piedras preciosas y demás (que los hay). Más de 1000€; este es el precio del iPhone X Y es que el precio del iPhone X en España parte de los 1.159€, pues al igual que en anteriores entregas, disponemos de distintos modelos con capacidades diferentes; concretamente dos. A modo de resumen rápido, vamos a dejar aquí debajo la lista de precios oficiales de las variantes para algunos países: - iPhone X 64GB - EUR: 1.159,00€ - MEX: 23.499,00$ - USA: 999,00$ -

### test_query1481 · negative_test_query1481_00004 · PARTIAL

Windows 266323 / 772895 · Qwen rank 2 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 10487 passage 1

Shares iPhone X unveiling in September 2017, its pronunciation and tenth anniversary, with separate product context.

Evaluation | Training
---|---
در سپتامبر سال ۲۰۱۷ و در دهمین سالگرد معرفی اولین گوشی آیفون، اپل سری آیفون ایکس (iPhone X) را معرفی کرد، که شامل آیفون XR,X,XS maxو، XS می‌شود، البته اپل در مراسم معرفی این دستگاه از نام آیفون ۱۰ نیز استفاده کرد. آیفون ۱۰ یک محصول کاملاً جدید و نوآورانه محسوب می‌شود. اپل در آیفون ایکس، سبک طراحی سنتی خود را تغییر داده و چندین و چند قابلیت ویژه و کاملاً جدید را نیز به این گوشی اضافه کرده‌است. بدنه دستگاه از یک قاب فولادی و شیشه تقویت شده ساخته شده و قسمت پشتی که دوربین در آن تعبیه شده کمی برآمده‌است. استفاده از شیشه به جای فلز در پشت گوشی باعث شده تا امکان شارژ بدون سیم Qi نیز در آیفون ۱۰ وجود داشته باشد. صفحه نمایش | iPhone X (X pronounced &quot;ten&quot; ) is a phablet designed, developed, and marketed by Apple Inc. Apple CEO Tim Cook announced the iPhone X on September 12, 2017, alongside the iPhone 8 and iPhone 8 Plus at the Steve Jobs Theater in the Apple Park campus. The phone is slated for release on November 3, 2017. This iPhone marks the iPhone&#x27;s tenth anniversary, with &quot;X&quot; being the symbol for &quot;ten&quot; in Roman numerals.

### test_query1481 · negative_test_query1481_00007 · PARTIAL

Windows 266329 / 1401635 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 36316 passage 0

Shares A15 chip, 120 Hz display on the Pro and four iPhone 13 models with different prices and other specifications.

Evaluation | Training
---|---
از پردازنده Apple A15 Bionic بهره‌مند است. آیفون ۱۳ اولین آیفونی بود که از رفرش‌ریت ۱۲۰هرتز بهرمند شد و از قابلیت عکاسی ماکرو بهرمند بود و از حافظه ۱ ترابایتی بهرمند بود و همچنین ناچ نسبت به آیفون ۱۲ کوچکتر شده بود حجم باتری نسبت به آیفون ۱۲ پیشرفت قابل توجهی کرده بود مخصوصاً نسخه pro max و همچنین قابلیت شارژ با شارژر ۲۷ وات را دارا بود. عکاسی شب پیشرفت قابل توجهی داشت. آیفون آیفون ۱۳ مینی، معمولی، پرو و پرو مکس به ترتیب در نسخه‌های پایه ۷۹۹٬۸۹۹٬۹۹۹٬۱۰۹۹دلار بود | （原标题：iPhone13杀到：罕见降价 最多暴降800元！史上最强芯片降维打击） 科技界春晚苹果秋季发布会9月15日凌晨1点如期而至！发布会相关内容迅速冲上了微博热搜第一。 如外界所料，苹果在此次发布会上发布了最新款iPhone，命名iPhone13，用上了强劲的A15仿生芯片、OLED屏幕，但出人意料的是，iPhone13竟然“赶上了”安卓手机，Pro版本最新用上了120HZ刷新了屏幕，可助力用户畅玩游戏不卡顿，且支持刷新率自动适应。另外，在去年以来全球供应链紧张，半导体价格持续上涨背景下，iPhone13竟然降价了，降幅300-800元不等。 据苹果官网，iPhone13mini国行起售价为5199元，iPhone13起售价为5999元，iPhone13Pro起售价为7999元，顶配的iPhone13ProMax售价为12999元，全系列9月17日起开始预购，9月24日正式发售，新款平板电脑iPadmini起售价为3799元。

### test_query1482 · negative_test_query1482_00000 · PARTIAL

Windows 266330 / 531089 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12259 passage 14

Shares pseudoplastic viscosity decreasing with increasing shear, with different polymer cases and ketchup example.

Evaluation | Training
---|---
سیالات پلیمری اعم از محلولهای پلیمری یا مذابهای پلیمری سیالات غیرنیوتنی می‌باشند، بطوری‌که ویسکوزیته اکثر آن‌ها با افزایش شدت میدان جریان کاهش می‌یابد، به این دسته از سیالات، سیالات شبه پلاستیک گفته می‌شود. موارد خیلی کمی مانند سوسپانسیونهای غلیظ پلیمری وجود دارد که ویسکوزیته آن‌ها با افزایش شدت میدان جریان افزایش می‌یابد. به این سیالات، سیالات دیلاتانت گفته می‌شود. از طرف دیگر بسته به چگونگی عکس‌العمل سیالات در مقابل نیروهای اعمالی، سیالات به دو دسته سیالات ویسکو و سیالات ویسکوالاستیک تقسیم‌بندی می‌شوند. سیالات ویسکوز به سیالاتی گفته می‌شود که تنشهای اعمالی در آن‌ها صرف جریان یا تغییر | w pseudoplastic fluids behave: their viscosity (resistance to flow) decreases with increasing shear rate. The faster the ketchup is sheared (by shaking or tapping the bottle), the more fluid it becomes. After the shear is removed the ketchup thickens to its original viscosity.

### test_query1482 · negative_test_query1482_00006 · PARTIAL

Windows 266339 / 675386 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_cm8k.jsonl` line 6410 passage 13

Shares measuring torque at known rotation speed on a spindle immersed in fluid, with different vessel and model details.

Evaluation | Training
---|---
این دستگاه که یکی از سادهترین انواع ویسکومترها می‌باشد، در واقع طرح اصلاح شده‌ای از ویسکو مترهای استوانهای هم محور است که در آن‌ها شعاع کاپ تا حدی مؤثری بزرگ گشته‌است. منحنی جریان می‌تواند با انجام اندازه‌گیری‌هایی بر روی گشتاور مورد نیاز جهت چرخاندن یک میله استواند ای غوطه ور در یک سیال بی‌نهایت، با سرعتهای مشخصی مختلف، بدست آورده شود. سیال در ظرفی قرار دارد که شعاع آن به مراتب بزرگتر از شعاع میله می‌باشد به نحویکه دیواره‌های ظرف هیچ اثری روی حرکت برشی سیال اعمال نمی‌نمایند. | User: rewrite this sentence: &quot;The Brookfield viscometer measures viscosity by sensing thetorque required to rotate a spindle at constant speed while immersed in a fluid&quot; Assistant: &quot;The Brookfield viscometer determines viscosity by detecting the torque needed to spin a spindle at a uniform speed when submerged in a fluid.&quot;

### test_query1484 · negative_test_query1484_00000 · PARTIAL

Windows 266351 / 549453 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 13433 passage 0

Shares Thetis dipping Achilles in Styx, holding his heel, and Paris killing him with an arrow there, with other anatomy and myth details.

Evaluation | Training
---|---
مادر آشیل، تتیس ایزدبانو، آشیل را در رودخانه استوکس که پیرامون جهان مردگان را فراگرفته است، فروبرد و آشیل روئین‌تن شد.نقطه آسیب‌پذیری آشیل در پاشنه پا بود، زیرا مادرش در هنگام غوطه دادن، پاشنه پای او را به دست گرفته بود. در جنگ‌های تروا، پاریس تیری بر پاشنه پای او زد و آشیل مرد. | familial hypercholesterolemia. The Achilles&#x27; tendon is often tested as part of a neurological examination. In this examination, the tendon is hit with a tendon hammer. This tests the S1 and S2 spinal nerves. A healthy response is plantar flexion of the foot. Society and culture The name Achilles&#x27; heel comes from Greek mythology. Achilles&#x27; mother, the goddess Thetis, received a prophecy of her son&#x27;s death. Hearing this, she dipped him into the River Styx to protect his body from harm. However, she kept hold of his heel, meaning that the water did not touch this part of his body and it was therefore vulnerable. During the Trojan War, Achilles was struck on his unprotected heel by a poisoned arrow shot by Paris, that killed him. In the same war, after killing Hector, Achilles is said to have cut behind Hector&#x27;s Achilles tendons, and threaded leather thongs through the incisions in order to drag him behind a chariot. History The oldest-known written record of the tendon being named for Achilles is in 1693 by the Flemish/Dutch anatomist Philip Verheyen. In his widely used text

### test_query1484 · negative_test_query1484_00000 · PARTIAL

Windows 266351 / 400948 · Qwen rank 4 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2043 passage 5

Shares Achilles dying from an arrow in his sole vulnerable heel, with separate invulnerability origin and Palladium details.

Evaluation | Training
---|---
مادر آشیل، تتیس ایزدبانو، آشیل را در رودخانه استوکس که پیرامون جهان مردگان را فراگرفته است، فروبرد و آشیل روئین‌تن شد.نقطه آسیب‌پذیری آشیل در پاشنه پا بود، زیرا مادرش در هنگام غوطه دادن، پاشنه پای او را به دست گرفته بود. در جنگ‌های تروا، پاریس تیری بر پاشنه پای او زد و آشیل مرد. | naged to kill Achilles with an arrow in the heel. Achilles&#x27; heel was the only part of his body which was not invulnerable to damage by human weaponry. Before they could take Troy, the Greeks had to steal from the citadel the wooden image of Pallas Athena (the Palladium). Finally,

### test_query1484 · negative_test_query1484_00003 · PARTIAL

Windows 266354 / 654306 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_cm8k.jsonl` line 4228 passage 5

Shares Baldur&#x27;s invulnerability except mistletoe and death from it, with English family, Loki and aftermath details.

Evaluation | Training
---|---
بالدر، در افسانه‌های اسکاندیناوی روئین‌تن است و همه عناصر سوگند خورده‌اند که به او آسیب نرسانند، جز گیاه حقیر دبق و همین گیاه سرانجام بالدر را از بین می‌برد. | Assistant: &quot;The Death of Baldur,&quot; also known as &quot;The Myth of Baldur,&quot; is a Norse myth that tells the story of the death of the beloved god Baldur. According to the myth, Baldur was the son of Odin, the chief god, and Frigg, the goddess of love and beauty. He was known for his invulnerability and was loved by all beings. However, Loki, the trickster god, discovered that Baldur had a weakness - mistletoe. Loki crafted a spear made of mistletoe and tricked Baldur&#x27;s blind brother, Hodur, into throwing it at Baldur. The spear pierced Baldur&#x27;s heart, killing him instantly. The gods were devastated by Baldur&#x27;s death and attempted to bring him back to life, but their efforts were in vain. Baldur&#x27;s death led to a series of events that ultimately led to the destruction of the gods during the Ragnarok.

### test_query1485 · negative_test_query1485_00001 · PARTIAL

Windows 266360 / 416181 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2661 passage 14

Shares sovereign city-state status, second-smallest rank and Monte Carlo&#x27;s prominence, with differing density rank and other geography.

Evaluation | Training
---|---
شاهزاده‌نشین موناکو یک دولت‌شهر و بعد از واتیکان دومین کشور کوچک غیروابستهٔ جهان است. مشهورترین شهر آن مونت‌کارلو است. موناکو همچنین از نظر تراکم جمعیت در ردهٔ دوم کشورهای متراکم قرار دارد. | Monaco (;), officially the Principality of Monaco (), is a sovereign city-state and microstate, located on the French Riviera in Western Europe. France borders the country on three sides while the other side borders the Mediterranean Sea. Monaco has an area of and a population of about 37,800; it is the second smallest and the most densely populated country in the world. Monaco has a land border of , a coastline of , and a width that varies between 1700 and. The highest point in the country is a narrow pathway named Chemin des Révoires on the slopes of Mont Agel, in the Les Révoires Ward, which is 161 m above sea level. Monaco&#x27;s most populous Quartier is Monte Carlo and the most populous Ward is Larvotto/Bas Moulins. Through land reclamation, Monaco&#x27;s land mass has expanded by twenty percent. Although small, Monaco is very old and quite well known, especially because of its status as a playground for the rich and famous, who are a spectacle for tourists and an economic engine in the Mediterranean. In 2014, it was noted about 30% of the population was made up of millionaires,

### test_query1485 · negative_test_query1485_00001 · PARTIAL

Windows 266360 / 710613 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 2531 passage 5

Shares sovereign city-state and second-smallest rank, with different density ranking and fuller English detail on Monaco.

Evaluation | Training
---|---
شاهزاده‌نشین موناکو یک دولت‌شهر و بعد از واتیکان دومین کشور کوچک غیروابستهٔ جهان است. مشهورترین شهر آن مونت‌کارلو است. موناکو همچنین از نظر تراکم جمعیت در ردهٔ دوم کشورهای متراکم قرار دارد. | Monaco ( ; ] ), officially the Principality of Monaco (French: &quot;Principauté de Monaco&quot; ), is a sovereign city-state, country and microstate located on the French Riviera in Western Europe. France borders the country on three sides while the other side borders the Mediterranean Sea. Monaco has an area of 2.02 km² and a population of about 38,400, according to the last census of 2016. With 19,009 inhabitants per km², it is the second-smallest and most densely populated sovereign state in the world. Monaco has a land border of 5.47 km , a coastline of 3.83 km , and a width that varies between 1700 and . The highest point in the country is a narrow pathway named Chemin des Révoires on the slopes of Mont Agel, in the Les Révoires &quot;Ward&quot;, which is 161 m above sea level. Monaco&#x27;s most populous &quot;Quartier&quot; is Monte Carlo and the most populous &quot;Ward&quot; is Larvotto/Bas Moulins. Through land reclamation, Monaco&#x27;s land mass has expanded by twenty percent; in 2005, it had an area of only 1.974 km² . Monaco is known as a playground for the rich and famous, due to its tax laws. In 2014, it was

### test_query1485 · negative_test_query1485_00001 · PARTIAL

Windows 266360 / 416180 · Qwen rank 4 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 2661 passage 13

Shares Monaco as second-smallest and highly dense, with conflicting rank and different geography.

Evaluation | Training
---|---
شاهزاده‌نشین موناکو یک دولت‌شهر و بعد از واتیکان دومین کشور کوچک غیروابستهٔ جهان است. مشهورترین شهر آن مونت‌کارلو است. موناکو همچنین از نظر تراکم جمعیت در ردهٔ دوم کشورهای متراکم قرار دارد. | Maritimes département on three sides, with one side bordering the Mediterranean Sea. Its center is about 16 km from Italy and only 13 km northeast of Nice, France. It has an area of or 202 ha and a population of 36,371, making Monaco the second smallest and the most densely populated country in the world. The country has a land border of only , a coastline of , a maritime claim that extends ,

### test_query1485 · negative_test_query1485_00003 · PARTIAL

Windows 266362 / 390894 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 821 passage 5

Shares Rome enclave, 44 hectares and smallest by area and population, with different population and sovereignty descriptions.

Evaluation | Training
---|---
واتیکان کشوری است مستقل که در درون شهر رم در کشور ایتالیا جای دارد. واتیکان محل اقامت پاپ، رهبر کاتولیک‌های جهان و مرکز کلیسای کاتولیک است. واتیکان با مساحتی در حدود ۴۴ هکتار، کوچک‌ترین کشور دنیا و با جمعیتی در حدود ۸۰۰ نفر، کم‌جمعیت‌ترین کشور مستقل دنیا محسوب می‌شود. | Vatican City (/ ˈvætɪkən ˈsɪti / (listen); Italian: Città del Vaticano (tʃitˈta ddel vatiˈkaːno); Latin: Civitas Vaticana), officially Vatican City State or the State of Vatican City (Italian: Stato della Città del Vaticano; Latin: Status Civitatis Vaticanae), is a country located within the city of Rome. With an area of approximately 44 hectares (110 acres), and a population of 1,000, it is the smallest state in the world by both area and population. However, formally it is not sovereign, with sovereignty being held by the Holy See.

### test_query1485 · negative_test_query1485_00003 · PARTIAL

Windows 266362 / 565073 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 14477 passage 6

Shares independent Vatican City and its pope and roughly 800 residents, with more English treaty and election history.

Evaluation | Training
---|---
واتیکان کشوری است مستقل که در درون شهر رم در کشور ایتالیا جای دارد. واتیکان محل اقامت پاپ، رهبر کاتولیک‌های جهان و مرکز کلیسای کاتولیک است. واتیکان با مساحتی در حدود ۴۴ هکتار، کوچک‌ترین کشور دنیا و با جمعیتی در حدود ۸۰۰ نفر، کم‌جمعیت‌ترین کشور مستقل دنیا محسوب می‌شود. | English use was in 1622, with the meaning &quot;sacerdotal government under divine inspiration&quot; (as in Biblical Israel before the rise of kings); the meaning &quot;priestly or religious body wielding political and civil power&quot; is recorded from 1825. Current theocracies Christian theocracies Holy See (Vatican City) Following the Capture of Rome on 20 September 1870, the Papal States including Rome with the Vatican were annexed by the Kingdom of Italy. In 1929, with the Lateran Treaty signed with the Italian Government, the new state of Vatican City (population 842) - with no connection with the former Papal States - was formally created and recognized as an independent state. The head of state of the Vatican is the pope, elected by the College of Cardinals, an assembly of Senatorial-princes of the Church, who are usually clerics, appointed as Ordinaries, but in the past have also included men who were not bishops nor clerics. A pope is elected for life, and either dies or may resign. Voting is limited to cardinals under 80 years of age. A Secretary for Relations with States, directly

### test_query1485 · negative_test_query1485_00003 · PARTIAL

Windows 266362 / 941921 · Qwen rank 5 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 1191 passage 1

Shares Pope leading the Catholic Church and Vatican City in Rome housing its central administration, with distinct sizes and church organization.

Evaluation | Training
---|---
واتیکان کشوری است مستقل که در درون شهر رم در کشور ایتالیا جای دارد. واتیکان محل اقامت پاپ، رهبر کاتولیک‌های جهان و مرکز کلیسای کاتولیک است. واتیکان با مساحتی در حدود ۴۴ هکتار، کوچک‌ترین کشور دنیا و با جمعیتی در حدود ۸۰۰ نفر، کم‌جمعیت‌ترین کشور مستقل دنیا محسوب می‌شود. | The Catholic Church, also known as the Roman Catholic Church, is the largest Christian church, with 1.3 billion baptized Catholics worldwide It is among the world&#x27;s oldest and largest international institutions, and has played a prominent role in the history and development of Western civilization. The church consists of 24 sui iuris churches, including the Latin Church and 23 Eastern Catholic Churches, which comprise almost 3,500 dioceses and eparchies located around the world. The pope, who is the bishop of Rome, is the chief pastor of the church. The bishopric of Rome, known as the Holy See, is the central governing authority of the church. The administrative body of the Holy See, the Roman Curia, has its principal offices in Vatican City, a small enclave of the Italian city of Rome, of which the pope is head of state.

### test_query1485 · negative_test_query1485_00005 · PARTIAL

Windows 266364 / 483440 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 2732 passage 4

Shares British rule and the 1997 lease-expiration transfer, with slightly different start year and other details.

Evaluation | Training
---|---
هنگ کنگ شهری است جزیره‌ای در چین. هنگ کنگ از سال ۱۸۴۲ تا ۱۹۹۷ جزو مستعمرات پادشاهی بریتانیا بود و در سال ۱۹۹۷ به خاطر انقضای پیمان قبلی به جمهوری خلق چین پیوست. بر پایهٔ قانون مقرر، قرار است هنگ کنگ تا سال ۲۰۴۷ از درجهٔ بالایی از خودمختاری برخوردار باشد. | British Hong Kong was the period during which Hong Kong was under British Crown rule from 1841 to 1997 (excluding the Japanese occupation from 1941 to 1945). It was established as a Crown colony and later designated a British Dependent Territory in 1981. Hong Kong Island was ceded to the United Kingdom by the Qing dynasty of China after the First Opium War (1839 -- 42). The Kowloon Peninsula was added to the colony after the Second Opium War (1856 -- 60). Finally, in 1898, the New Territories were added under a 99 - year lease. Although Hong Kong Island and Kowloon were ceded to Britain in perpetuity, the New Territories -- which comprised over 90 per cent of Hong Kong&#x27;s land -- had such a vital role in the economy that the British government agreed to transfer sovereignty of the entirety of Hong Kong to China upon the expiration of the lease in 1997. The transfer has been credited by some as marking the end of the British Empire.

### test_query1485 · negative_test_query1485_00005 · PARTIAL

Windows 266364 / 390925 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 825 passage 7

Shares British rule beginning in 1842 and the 1997 lease-expiration transfer, with distinct territorial and subsequent autonomy details.

Evaluation | Training
---|---
هنگ کنگ شهری است جزیره‌ای در چین. هنگ کنگ از سال ۱۸۴۲ تا ۱۹۹۷ جزو مستعمرات پادشاهی بریتانیا بود و در سال ۱۹۹۷ به خاطر انقضای پیمان قبلی به جمهوری خلق چین پیوست. بر پایهٔ قانون مقرر، قرار است هنگ کنگ تا سال ۲۰۴۷ از درجهٔ بالایی از خودمختاری برخوردار باشد. | British Hong Kong was the period during which Hong Kong was under British Crown rule from 1842 to 1997 (excluding the Japanese occupation from 1941 to 1945). It was established as a Crown colony and later designated a British Dependent Territory in 1981. Hong Kong Island was ceded to the United Kingdom by the Qing dynasty of China after the First Opium War (1839 -- 1842). The Kowloon Peninsula was added to the colony after the Second Opium War (1856 -- 1860). Finally, in 1898, the New Territories were added under a 99 - year lease. Although Hong Kong Island and Kowloon were ceded to Britain in perpetuity, the New Territories -- which comprised over 90 per cent of Hong Kong&#x27;s land -- had such a vital role in the economy that the British government agreed to transfer sovereignty of the entirety of Hong Kong to China upon the expiration of the lease in 1997. The transfer has been considered by many as marking the end of the British Empire.

### test_query1485 · negative_test_query1485_00005 · PARTIAL

Windows 266364 / 483441 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 2732 passage 6

Shares Hong Kong going from British rule beginning in 1842 to the PRC in 1997 as the lease expired, with separate territory and autonomy details.

Evaluation | Training
---|---
هنگ کنگ شهری است جزیره‌ای در چین. هنگ کنگ از سال ۱۸۴۲ تا ۱۹۹۷ جزو مستعمرات پادشاهی بریتانیا بود و در سال ۱۹۹۷ به خاطر انقضای پیمان قبلی به جمهوری خلق چین پیوست. بر پایهٔ قانون مقرر، قرار است هنگ کنگ تا سال ۲۰۴۷ از درجهٔ بالایی از خودمختاری برخوردار باشد. | The transfer of sovereignty over Hong Kong, commonly known as the handover of Hong Kong (or simply ``the Handover &#x27;&#x27;, also`` the Return&#x27;&#x27; in mainland China) was the transition of control over the former British colony of Hong Kong from the United Kingdom to the People&#x27;s Republic of China on 1 July 1997. The returned territory comprised Hong Kong Island and the Kowloon Peninsula, which were respectively ceded to Britain in 1842 and 1860, as well as the New Territories, which were leased for 99 years from 1898. The transfer was arranged to coincide with the expiration of this lease on the previous day, 30 June 1997. This event marked the end of British rule in Hong Kong, and is regarded by some as the end of the British Empire.

### test_query1485 · negative_test_query1485_00005 · PARTIAL

Windows 266364 / 483442 · Qwen rank 5 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 2732 passage 9

Shares 1842 British acquisition and 1997 return to China when the lease expired, with different ceremonial and later autonomy details.

Evaluation | Training
---|---
هنگ کنگ شهری است جزیره‌ای در چین. هنگ کنگ از سال ۱۸۴۲ تا ۱۹۹۷ جزو مستعمرات پادشاهی بریتانیا بود و در سال ۱۹۹۷ به خاطر انقضای پیمان قبلی به جمهوری خلق چین پیوست. بر پایهٔ قانون مقرر، قرار است هنگ کنگ تا سال ۲۰۴۷ از درجهٔ بالایی از خودمختاری برخوردار باشد. | The Handover of Hong Kong (or simply ``the Handover &#x27;&#x27;), also known as`` the Return&#x27;&#x27; in mainland China, was the transfer of sovereignty over Hong Kong from the United Kingdom to China in a ceremony on 30 June 1997. The territory of Hong Kong comprised Hong Kong Island and the Kowloon Peninsula, which were ceded to Britain in 1842 and 1860, respectively, and the New Territories, which was leased for 99 years in 1898. The retrocession of Hong Kong Island and Kowloon was conducted to coincide with the expiration of the New Territories&#x27; lease at midnight on 30 June. The landmark event marked the end of British rule in Hong Kong, and is regarded by some as marking the end of the British Empire.

### test_query1485 · negative_test_query1485_00006 · PARTIAL

Windows 266365 / 721446 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 3824 passage 5

Shares Macau as former Portuguese colony and now part of China, with fuller English geography and population.

Evaluation | Training
---|---
ماکائو شبه‌جزیره‌ای در دریای جنوبی چین است. تا همین سال‌های نزدیک مستعمرهٔ پرتغال بود ولی اکنون بخشی از خاک جمهوری خلق چین است. | Macau ( ), also spelled Macao and officially the Macao Special Administrative Region of the People&#x27;s Republic of China, is an autonomous region on the western side of the Pearl River estuary in East Asia. Macau is bordered by the city of Zhuhai in Mainland China to the north and the Pearl River Delta to the east and south. Hong Kong lies about 64 km to its east across the Delta. With a population of 650,900 living in an area of 30.5 km2 , it is the most densely populated region in the world. A former Portuguese colony, it was returned to Chinese sovereignty on 20 December 1999.

### test_query1485 · negative_test_query1485_00006 · PARTIAL

Windows 266365 / 481325 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 1640 passage 0

Shares Portuguese colonial rule and return of Macau to China, with separate dates and legal status details.

Evaluation | Training
---|---
ماکائو شبه‌جزیره‌ای در دریای جنوبی چین است. تا همین سال‌های نزدیک مستعمرهٔ پرتغال بود ولی اکنون بخشی از خاک جمهوری خلق چین است. | Macau was formerly a colony of the Portuguese Empire, after Ming China leased the territory as a trading post in 1557. Originally governing under Chinese authority and sovereignty, Portugal was given perpetual occupation rights for Macau in 1887. Macau remained under Portuguese control until 1999, when it was returned to China. As a special administrative region, Macau maintains a separate political and economic system apart from mainland China.

### test_query1485 · negative_test_query1485_00006 · PARTIAL

Windows 266365 / 394652 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train.jsonl` line 1384 passage 2

Shares Macau as part of the PRC, with distinct former Portuguese rule and SAR details.

Evaluation | Training
---|---
ماکائو شبه‌جزیره‌ای در دریای جنوبی چین است. تا همین سال‌های نزدیک مستعمرهٔ پرتغال بود ولی اکنون بخشی از خاک جمهوری خلق چین است. | The Macau Special Administrative Region (; , ; Portuguese: &quot;Região Administrativa Especial de Macau&quot; ; abbreviated &quot;RAEM&quot;), commonly known as Macau or Macao (, or informally as 馬交 &quot;Mǎjiāo&quot;) is one of the two special administrative regions (SARs) of the China (PRC), along with Hong Kong.

### test_query1485 · negative_test_query1485_00006 · PARTIAL

Windows 266365 / 822612 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_mhret.jsonl` line 4158 passage 0

Shares former Portuguese colony Macau now in the PRC, with distinct peninsula and park details.

Evaluation | Training
---|---
ماکائو شبه‌جزیره‌ای در دریای جنوبی چین است. تا همین سال‌های نزدیک مستعمرهٔ پرتغال بود ولی اکنون بخشی از خاک جمهوری خلق چین است. | Coloane Park is a large park located on the southern section of Coloane Island in the former Portuguese colony of Macau, now a Special Administrative Region of the People&#x27;s Republic of China.

### test_query1485 · negative_test_query1485_00006 · PARTIAL

Windows 266365 / 1001397 · Qwen rank 5 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 4514 passage 2

Shares Macau formerly Portuguese and now under the PRC, with additional jurisdictional categories and Hong Kong.

Evaluation | Training
---|---
ماکائو شبه‌جزیره‌ای در دریای جنوبی چین است. تا همین سال‌های نزدیک مستعمرهٔ پرتغال بود ولی اکنون بخشی از خاک جمهوری خلق چین است. | Special administrative regions of the People&#x27;s Republic of China (PRC), which are regarded as subdivisions of the PRC but remained distinct governing authorities, juridical and capitalist systems from the mainland : Hong Kong, a quasi-dependent territory under PRC rule, formerly a British colony Macau, a quasi-dependent territory under PRC rule, formerly a Portuguese colony

### test_query1487 · negative_test_query1487_00001 · DIFFERENT

Windows 266376 / 1371683 · Qwen rank 5 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 26407 passage 8

Different administrative entities sharing Abbasabad, Kelar and Mazandaran names.

Evaluation | Training
---|---
کلارآباد با جمعیت ثابت ۶،۲۶۷ نفر در شهرستان عباس‌آباد و بخش کلار قرار دارد . این شهر در مسیر چالوس به عباس آباد در فاصله ۱۳ کیلومتری مرکز شهرستان و ۱۸ کیلومتری شهر چالوس قرار دارد.کلارآباد یکی از مناطق قدیمی، زیبا و پرجاذبهٔ شمال کشور است که در غرب استان مازندران واقع شده‌است و دارای آب‌وهوای معتدل خزری است. | Kelar-e Sharqi Rural District () is in Kelar District of Abbasabad County, Mazandaran province, Iran. Its capital is the village of Charez. Prior to the formation of the rural district, its constituent villages were in the former Kelarabad Rural District of the former Abbasabad District of Tonekabon County.

### test_query1488 · negative_test_query1488_00002 · PARTIAL

Windows 266381 / 962870 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 2284 passage 5

Shares the distinction between full private ownership and co-ownership by several people, with different rights and categories.

Evaluation | Training
---|---
«مالکیت مفروز و مشاع»: همین که مالکیت خصوصی، گاهی فردی و گاهی جمعی است، این موضوع سبب می‌شود که مالکیت به مفروز و مشاع نیز تقسیم گردد؛ وقتی یک نفر مالک تمام شیء (خانه و …) باشد مالکیت او را «مفروز» گویند و این در مقابل مالکیت مشاع است که افراد با هم سهیم و شریک هستند و خود به خود سهم افراد درهم است. این شرکت سبب می‌شود مالکیت را «مشاع» گویند. البته شرکت در یک مال، گاهی به صورت شرکت «مشاع» است و گاهی «کلّی فی المعین» که این دو از نظر حقوقی متفاوت است. برخی از تفاوت‌ها در بحث خمس تحت عنوان «شرکت جامعه در عین اموال» از بحث «مشاع» تفاوت می‌کند. | niej korzyści. To najwyższy stopień prawny, dający swobodę w kształtowaniu nieruchomości według własnych potrzeb. Pełna własność daje prawo do swobodnego dysponowania nieruchomością, budowy na niej, sprzedaży czy dziedziczenia. Współwłasność: Nieruchomość należy do kilku właścicieli, zazwyczaj z określonymi udziałami. Decyzje dotyczące nieruchomości podejmowane są wspólnie, co wymaga współpracy i zgody współwłaścicieli. Współwłasność wymaga wspólnych decyzji współwłaścicieli, co może prowadzić do konieczności kompromisów.

### test_query1489 · negative_test_query1489_00000 · PARTIAL

Windows 266387 / 766333 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 9571 passage 2

Shares Reykjavík&#x27;s latitude and northernmost sovereign capital status, with distinct daylight, tourism and population details.

Evaluation | Training
---|---
شهر ریکیاویک شمالی‌ترین پایتخت جهان است و در مدار&#x27;۰۸°۶۴ شمالی قرار گرفته که با مدار قطبی (در&#x27;۳۳°۶۶ شمالی) فاصله چندانی ندارد. این شهر در زمستان تنها چهار ساعت در روز نور خورشید دارد و شب‌های تابستانی آن به روشنی روز هستند. مردم محلی برای این شهر لقب Stærsta smáborg í heimi را بکار می‌برند که معنی آن می‌شود «بزرگ‌ترین شهر کوچک دنیا». | Reykjavík ( , ; ] ) is the capital and largest city of Iceland. It has a latitude of 64°08&#x27; N, making it the world&#x27;s northernmost capital of a sovereign state, and is a popular tourist destination. It is located in southwestern Iceland, on the southern shore of Faxa Bay. With a population of around 123 300 (and over 216 940 in the Capital Region), it is the heart of Iceland&#x27;s cultural, economic and governmental activity.

### test_query1489 · negative_test_query1489_00001 · PARTIAL

Windows 266388 / 1275381 · Qwen rank 2 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 1918 passage 10

Shares Greater Reykjavík including the capital and six surrounding municipalities, with distinct city versus regional population details.

Evaluation | Training
---|---
ریکیاویک ۴۰ درصد جمعیت ایسلند را در خود جا داده‌است. منطقه ریکیاویک بزرگ دربرگیرنده شش شهرداری دیگر به نام‌های زیر است: | The Capital Region ( ) is a region in southwestern Iceland that comprises the national capital Reykjavík and six municipalities around it. Each municipality has its own elected council. Municipal governments in the region cooperate extensively in various fields: for example waste policy, shared public transport and a joint fire brigade. The region is home to 64% of Iceland&#x27;s population.

### test_query1489 · negative_test_query1489_00006 · PARTIAL

Windows 266393 / 478773 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 426 passage 10

Shares British and later American wartime deployments and economic gains in Reykjavík, with separate troop and infrastructure details.

Evaluation | Training
---|---
در طول جنگ جهانی دوم، ایسلند توسط نیروهای بریتانیایی و سپس آمریکایی اشغال شد که منجر به رونق چشمگیری در اقتصاد و زیرساخت‌های این کشور شد. این دوره از رونق به تبدیل ریکیاویک به شهری پر رونق با ساختمان‌ها، جاده‌ها و تأسیسات عمومی جدید کمک کرد. | At its peak, Britain had approximately 25,000 troops stationed in Iceland, all but eliminating unemployment in Reykjavík and other strategically important places. In July 1941, the Althingi adopted the American–Icelandic defence agreement, passing responsibility for Iceland&#x27;s defence to the United States. As many as 40,000 American soldiers were then stationed on the island, outnumbering the native population of adult men. (Iceland&#x27;s total native population during the war was approximately 120,000.)

### test_query1490 · negative_test_query1490_00000 · PARTIAL

Windows 266395 / 1388132 · Qwen rank 1 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 31714 passage 0

Shares the term&#x27;s Sanskrit meaning plus use of herbs and massage, with different holistic theory and global use details.

Evaluation | Training
---|---
آیوروِدا (به سانسکریت: आयुर्वेद به معنی «علم زندگی») یک علم باستانی و کهن و نزد بسیاری از افراد هندی و اروپا و آمریکا است که از هندوستان ریشه گرفته و به خصوص در هند بسیار مرکز توجه است، اگرچه در کشورهای دیگر نیز در قالب طب جایگزین استفاده می‌شود. در آیورودا از گیاهان طبی، ماساژ و یوگا برای درمان بیماران استفاده می‌شود. | What is Ayurveda? The word &quot;Ayurveda&quot; derived from Sanskrit, the ancient language of India is composed of the words &quot;Ayur&quot; meaning &quot;life&quot; and &quot;Veda&quot; meaning &quot;knowledge, wisdom&quot;. Ayurveda therefore means nothing less than &quot;knowledge of life&quot;. This fundamental knowledge is the basis of the science of the globality of life (holistic approach). According to the Ayurvedic concept, the body should not be examined separately from the soul and the person should not be cut off from his environment. Between the two exist countless complex interactions and associations. As a result, Ayurvedic diagnosis and therapies take into account all interactions in all areas of human life such as emotions, reason, body, behavior, living environment, social life and seasons. The uses of Ayurveda are varied. They are based on established dietary rules, adapted to the individual constitution of each individual, on a phytotherapy of 3000 different aromatic plants. It includes a wide variety of purification techniques (e.g., Panchakarma), massages and many beneficial treatments - all combined with a spiritual

### test_query1490 · negative_test_query1490_00000 · PARTIAL

Windows 266395 / 1496104 · Qwen rank 2 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 5628 passage 15

Shares Indian origin, wide Indian use and alternative-medicine status, with distinct evaluation and practice details.

Evaluation | Training
---|---
آیوروِدا (به سانسکریت: आयुर्वेद به معنی «علم زندگی») یک علم باستانی و کهن و نزد بسیاری از افراد هندی و اروپا و آمریکا است که از هندوستان ریشه گرفته و به خصوص در هند بسیار مرکز توجه است، اگرچه در کشورهای دیگر نیز در قالب طب جایگزین استفاده می‌شود. در آیورودا از گیاهان طبی، ماساژ و یوگا برای درمان بیماران استفاده می‌شود. | Ayurveda () is an alternative medicine system with historical roots in the Indian subcontinent. It is heavily practiced in India and Nepal, where around 80% of the population report using Ayurveda. The theory and practice of Ayurveda is pseudoscientific.

### test_query1490 · negative_test_query1490_00000 · PARTIAL

Windows 266395 / 972692 · Qwen rank 4 · Bison PARTIAL · `final_mix/train/ctx_rrfull20.jsonl` line 2807 passage 13

Shares Ayurveda&#x27;s Indian origins, meaning, use of herbs and yoga, with distinct treatment methods and wellness claims.

Evaluation | Training
---|---
آیوروِدا (به سانسکریت: आयुर्वेद به معنی «علم زندگی») یک علم باستانی و کهن و نزد بسیاری از افراد هندی و اروپا و آمریکا است که از هندوستان ریشه گرفته و به خصوص در هند بسیار مرکز توجه است، اگرچه در کشورهای دیگر نیز در قالب طب جایگزین استفاده می‌شود. در آیورودا از گیاهان طبی، ماساژ و یوگا برای درمان بیماران استفاده می‌شود. | What is Ayurveda Ayurveda, known as “The Science of Life and Longevity”, provides practical tools for living life in balance. It is the traditional system of natural healing practiced in India for over 5,000 years. The goal of Ayurveda is to restore and maintain our state of balanced health focusing on proper nutrition, use of herbs, adequate lifestyle, right thinking, seasonal detoxification, along with the practice of Yoga and Meditation. Ayurveda approaches each individual based on their unique body – mind constitution, this way providing specific recommendations for better living. Variables such as diet, seasons, age, weather, relationships, work, can affect our state of balanced health. Knowing our original constitution enables us to make sound choices in our day to day lives to minimize and eliminate the causes of imbalance. From simple changes in our daily routine to the thorough detoxification process of Pancha Karma, Ayurveda creates radical changes resulting in self-healing, health and longevity.

### test_query1491 · negative_test_query1491_00004 · PARTIAL

Windows 266407 / 1505218 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 6818 passage 1

Shares the switch to onboard active radar for final approach, with different initial guidance and other system details.

Evaluation | Training
---|---
این موشک کروز ابتدا با ناوبری اینرسیایی به سوی هدف پرواز کرده و رادار آن زمانی روشن می‌شود که هدف در محدودهٔ برد راداری موشک قرار بگیرد. هدایت موشک سپس به شیوهٔ آشیانه‌یابی فعال راداری تغییر حالت می‌دهد. امواج رادار هدف را پیدا کرده و موشک را به سوی آن هدایت می‌کنند. | Stored horizontally in a launcher shelter with a movable roof, the missile was erected, fired vertically using rocket boosters to high altitude, and then tipped over into a horizontal Mach 2.5 cruise powered by ramjet engines. This lofted trajectory allowed the missile to operate at a maximum range as great as 430 mi (700 km). Controlled from the ground for most of its flight, when it reached the target area it was commanded to begin a dive, activating an onboard active radar homing seeker for terminal guidance. A radar proximity fuse detonated the warhead, either a large conventional explosive or the W40 nuclear warhead.

### test_query1492 · negative_test_query1492_00002 · PARTIAL

Windows 266414 / 574106 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15110 passage 8

Shares dodo remains of varying ages, bones in natural position and December 2005 Naturalis disclosure, with different excavation and museum details.

Evaluation | Training
---|---
در اکتبر ۲۰۰۵ یک گروه بین‌المللی از محققان، بخشی از مار آکس سانجز مهم‌ترین ناحیه شامل بقایای دودو را حفاری کردند. بقایای زیادی یافت شد، شامل استخوان‌های پرنده در مراحل مختلف بلوغ، و چندین استخوان که مسلماً متعلق به اسکلت یک پرنده بود و در جای طبیعی‌شان مانده بودند. این یافته‌ها در دسامبر ۲۰۰۵ در نچرالیس در لیدن عمومی شدند. پیش از این تعداد کمی نمونه پیوسته از دودو شناخته شده بود، بیشتر نمونه‌ها شامل استخوان‌های منفرد و خرد شده بود. موزه تاریخ طبیعی دوبلین و موزه تاریخ طبیعی دانشگاه آکسفورد و دیگران یک نمونه از سرهم‌بندی این بقایا دارند. یک تخم دودو در موزه لندن شرقی در آفریقای جنوبی در معرض نمایش | laria, the British had covered the swamp with hard core during their rule over Mauritius, which had to be removed. Many remains were found, including bones of at least 17 dodos in various stages of maturity (though no juveniles), and several bones obviously from the skeleton of one individual bird, which have been preserved in their natural position. These findings were made public in December 2005 in the Naturalis museum in Leiden. 63% of the fossils found in the swamp belonged to turtles of the extinct Cy

### test_query1492 · negative_test_query1492_00002 · PARTIAL

Windows 266415 / 613354 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 6

Shares Oxford head and foot and the only surviving dodo soft tissue, with distinct museum and historical provenance details.

Evaluation | Training
---|---
یک نمونه از سرهم‌بندی این بقایا دارند. یک تخم دودو در موزه لندن شرقی در آفریقای جنوبی در معرض نمایش است. تا همین اواخر، مهم‌ترین بقایای دست‌نخورده، که هم‌اکنون در موزه تاریخ طبیعی آکسفورد در معرض نمایش است، بخشی از اسکلت پای پرنده و سر که شامل تنها بافت نرم شناخته شدهٔ نمونه‌هاست، بود. | Neck voyage. The only known soft tissue remains, the Oxford head (specimen OUM 11605) and foot, belonged to the last known stuffed dodo, which was first mentioned as part of the Tradescant collection in 1656 and was moved to the Ashmolean Museum in 1659. It has been suggested that this might be the remains of the bird that Hamon L&#x27;Estrange saw in London, the bird sent by Emanuel Altham, or a donation by Thomas Herbert. Since the

### test_query1492 · negative_test_query1492_00002 · PARTIAL

Windows 266414 / 613361 · Qwen rank 4 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 15

Shares the articulated bones and December 2005 Naturalis announcement, with separate excavation history and taphonomy.

Evaluation | Training
---|---
در اکتبر ۲۰۰۵ یک گروه بین‌المللی از محققان، بخشی از مار آکس سانجز مهم‌ترین ناحیه شامل بقایای دودو را حفاری کردند. بقایای زیادی یافت شد، شامل استخوان‌های پرنده در مراحل مختلف بلوغ، و چندین استخوان که مسلماً متعلق به اسکلت یک پرنده بود و در جای طبیعی‌شان مانده بودند. این یافته‌ها در دسامبر ۲۰۰۵ در نچرالیس در لیدن عمومی شدند. پیش از این تعداد کمی نمونه پیوسته از دودو شناخته شده بود، بیشتر نمونه‌ها شامل استخوان‌های منفرد و خرد شده بود. موزه تاریخ طبیعی دوبلین و موزه تاریخ طبیعی دانشگاه آکسفورد و دیگران یک نمونه از سرهم‌بندی این بقایا دارند. یک تخم دودو در موزه لندن شرقی در آفریقای جنوبی در معرض نمایش | of one individual bird, which have been preserved in their natural position. These findings were made public in December 2005 in the Naturalis museum in Leiden. 63% of the fossils found in the swamp belonged to turtles of the extinct Cylindraspis genus, and 7.1% belonged to dodos, which had been deposited within several centuries, 4,000 years ago. Subsequent excavations suggested that dodos and other animals became mired in the Mare aux Songes while trying to reach water during a long period of severe drought about 4,200 years ago. Furthermore, cyanobacteria thrived in the conditions created by the excrements of animals gathered around the swamp, which died of intoxication, dehydration, trampling, and miring. Though many small skeletal elements were found during the recent excavations of the swamp, few were found during the 19th century, probably owing to the employment of less refined methods when collecting. Louis Etienne Thirioux, an amateur naturalist at Port Louis, also found many dodo remains around 1900 from several locations. They included the first articulated specimen,

### test_query1492 · negative_test_query1492_00005 · PARTIAL

Windows 266418 / 613351 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 3

Shares 1693 estimate from Lamotius&#x27;s records, 1638 and 1662 sightings and debate about 1674, with differing red rail context.

Evaluation | Training
---|---
بحث‌هایی در مورد تاریخ انقراض دودوها وجود دارد. رابرتز و سولو بیان می‌کنند که تاریخ انقراض دودو به آخرین دید تأییدشده از پرنده، گزارش‌شده توسط دریانورد وُلکِرت اِوِرتسز، در ۱۶۶۲ بازمی‌گردد؛ اما بسیاری دیگر از منابع تاریخ حدسی‌تر ۱۶۸۱ را پیشنهاد می‌کنند. رابرتز و سولو اظهار می‌کنند که به‌دلیل آن‌که دیدن پرنده قبل از ۱۶۶۲ در ۱۶۳۸ بوده‌است، احتمالا دودو نزدیک سال ۱۶۶۰ خیلی کمیاب بوده؛ بنابراین، یک گزارش بحث‌انگیز از ۱۶۷۴ می‌تواند بی‌درنگ قابل اعتنا نباشد. تجزیه‌وتحلیل آماری از گزارش‌های شکار ایزاک جُهانز لامُتیِس یک تاریخ انقراض نو را در ۱۶۹۳ تخمین می‌زند، با ۹۵درصد فاصله اطمینان از | Island: The dodos on this islet may not necessarily have been the last members of the species. The last claimed sighting of a dodo was reported in the hunting records of Isaac Johannes Lamotius in 1688. Statistical analysis of these records by Roberts and Solow gives a new estimated extinction date of 1693, with a 95% confidence interval of 1688–1715. The authors also pointed out that because the last sighting before 1662 was in 1638, the dodo was probably already quite rare by the 1660s, and thus a disputed report from 1674 by an escaped slave cannot be dismissed out of hand. Anthony Cheke pointed out that some descriptions after 1662 use the names &quot;Dodo&quot; and &quot;Dodaers&quot; when referring to the red rail, indicating that they had been transferred to it after the disappearance of the dodo itself. Cheke therefore points to the 1662 description as the last credible observation. A 1668 account by English traveller John Marshall, who used the names &quot;Dodo&quot; and &quot;Red Hen&quot; interchangeably for the red rail, mentioned that the meat was &quot;hard&quot;, which echoes the description of the meat in the

### test_query1492 · negative_test_query1492_00005 · PARTIAL

Windows 266419 / 613351 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 3

Shares Lamotius&#x27;s records, the 1693 estimate and identical 95% confidence interval, with distinct subsequent evidence and historical reception.

Evaluation | Training
---|---
شکار ایزاک جُهانز لامُتیِس یک تاریخ انقراض نو را در ۱۶۹۳ تخمین می‌زند، با ۹۵درصد فاصله اطمینان از ۱۶۸۸تا ۱۷۱۵. با ملاحظهٔ بیشتر مدارک جزئی مانند گزارش‌های مسافران و فقدان گزارش‌های خوب پس از ۱۶۸۹، این محتمل است که دودو قبل از۱۷۰۰نا پدید شده‌است، آخرین دودو کمی بیش از یک سده از پیدا شدن گونه در ۱۵۸۱ درگذشت. تعداد کمی توجه ویژه به پرندهٔ منقرض‌شده کردند. در آغاز سدهٔ نوزدهم، یک موجود غریب به‌نظر می‌آمد، و بسیاری وجود آن را یک افسانه می‌پنداشتند. | Island: The dodos on this islet may not necessarily have been the last members of the species. The last claimed sighting of a dodo was reported in the hunting records of Isaac Johannes Lamotius in 1688. Statistical analysis of these records by Roberts and Solow gives a new estimated extinction date of 1693, with a 95% confidence interval of 1688–1715. The authors also pointed out that because the last sighting before 1662 was in 1638, the dodo was probably already quite rare by the 1660s, and thus a disputed report from 1674 by an escaped slave cannot be dismissed out of hand. Anthony Cheke pointed out that some descriptions after 1662 use the names &quot;Dodo&quot; and &quot;Dodaers&quot; when referring to the red rail, indicating that they had been transferred to it after the disappearance of the dodo itself. Cheke therefore points to the 1662 description as the last credible observation. A 1668 account by English traveller John Marshall, who used the names &quot;Dodo&quot; and &quot;Red Hen&quot; interchangeably for the red rail, mentioned that the meat was &quot;hard&quot;, which echoes the description of the meat in the

### test_query1492 · negative_test_query1492_00005 · PARTIAL

Windows 266418 / 574096 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15110 passage 3

Shares disagreement over extinction date and Evertsz&#x27;s 1662 last confirmed sighting and Lamotius&#x27;s records, with different estimates and sightings.

Evaluation | Training
---|---
بحث‌هایی در مورد تاریخ انقراض دودوها وجود دارد. رابرتز و سولو بیان می‌کنند که تاریخ انقراض دودو به آخرین دید تأییدشده از پرنده، گزارش‌شده توسط دریانورد وُلکِرت اِوِرتسز، در ۱۶۶۲ بازمی‌گردد؛ اما بسیاری دیگر از منابع تاریخ حدسی‌تر ۱۶۸۱ را پیشنهاد می‌کنند. رابرتز و سولو اظهار می‌کنند که به‌دلیل آن‌که دیدن پرنده قبل از ۱۶۶۲ در ۱۶۳۸ بوده‌است، احتمالا دودو نزدیک سال ۱۶۶۰ خیلی کمیاب بوده؛ بنابراین، یک گزارش بحث‌انگیز از ۱۶۷۴ می‌تواند بی‌درنگ قابل اعتنا نباشد. تجزیه‌وتحلیل آماری از گزارش‌های شکار ایزاک جُهانز لامُتیِس یک تاریخ انقراض نو را در ۱۶۹۳ تخمین می‌زند، با ۹۵درصد فاصله اطمینان از | tem. Some controversy surrounds the date of their extinction. The last widely accepted record of a dodo sighting is the 1662 report by shipwrecked mariner Volkert Evertsz of the Dutch ship Arnhem, who described birds caught on a small islet off Mauritius, now suggested to be Amber Island: The dodos on this islet may not necessarily have been the last members of the species. The last claimed sighting of a dodo was reported in the hunting records of Isaac Johannes Lamotius in 1688. Statistical analysis

### test_query1492 · negative_test_query1492_00005 · PARTIAL

Windows 266419 / 613347 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 0

Shares extinction by 1700 about a century after discovery and later recognition, with different exact dates and evidence.

Evaluation | Training
---|---
شکار ایزاک جُهانز لامُتیِس یک تاریخ انقراض نو را در ۱۶۹۳ تخمین می‌زند، با ۹۵درصد فاصله اطمینان از ۱۶۸۸تا ۱۷۱۵. با ملاحظهٔ بیشتر مدارک جزئی مانند گزارش‌های مسافران و فقدان گزارش‌های خوب پس از ۱۶۸۹، این محتمل است که دودو قبل از۱۷۰۰نا پدید شده‌است، آخرین دودو کمی بیش از یک سده از پیدا شدن گونه در ۱۵۸۱ درگذشت. تعداد کمی توجه ویژه به پرندهٔ منقرض‌شده کردند. در آغاز سدهٔ نوزدهم، یک موجود غریب به‌نظر می‌آمد، و بسیاری وجود آن را یک افسانه می‌پنداشتند. | been questioned by Errol Fuller, as the reaction to distress cries matches what was described for the red rail. Until this explanation was proposed, a description of &quot;dodos&quot; from 1681 was thought to be the last account, and that date still has proponents. Recently accessible Dutch manuscripts indicate that no dodos were seen by settlers in 1664–1674. It is unlikely the issue will ever be resolved, unless late reports mentioning the name alongside a physical description are rediscovered. The IUCN Red List accepts Cheke&#x27;s rationale for choosing the 1662 date, taking all subsequent reports to refer to red rails. In any case, the dodo was probably extinct by 1700, about a century after its discovery in 1598. The Dutch left Mauritius in 1710, but by then the dodo and most of the large terrestrial vertebrates there had become extinct. Even though the rareness of the dodo was reported already in the 17th century, its extinction was not recognised until the 19th century. This was partly because, for religious reasons, extinction was not believed possible until later proved so by

### test_query1492 · negative_test_query1492_00005 · PARTIAL

Windows 266418 / 613347 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 0

Shares the contested 1662 and 1681 dates and rarity in the later 1600s, with different interpretations and extinction estimates.

Evaluation | Training
---|---
بحث‌هایی در مورد تاریخ انقراض دودوها وجود دارد. رابرتز و سولو بیان می‌کنند که تاریخ انقراض دودو به آخرین دید تأییدشده از پرنده، گزارش‌شده توسط دریانورد وُلکِرت اِوِرتسز، در ۱۶۶۲ بازمی‌گردد؛ اما بسیاری دیگر از منابع تاریخ حدسی‌تر ۱۶۸۱ را پیشنهاد می‌کنند. رابرتز و سولو اظهار می‌کنند که به‌دلیل آن‌که دیدن پرنده قبل از ۱۶۶۲ در ۱۶۳۸ بوده‌است، احتمالا دودو نزدیک سال ۱۶۶۰ خیلی کمیاب بوده؛ بنابراین، یک گزارش بحث‌انگیز از ۱۶۷۴ می‌تواند بی‌درنگ قابل اعتنا نباشد. تجزیه‌وتحلیل آماری از گزارش‌های شکار ایزاک جُهانز لامُتیِس یک تاریخ انقراض نو را در ۱۶۹۳ تخمین می‌زند، با ۹۵درصد فاصله اطمینان از | been questioned by Errol Fuller, as the reaction to distress cries matches what was described for the red rail. Until this explanation was proposed, a description of &quot;dodos&quot; from 1681 was thought to be the last account, and that date still has proponents. Recently accessible Dutch manuscripts indicate that no dodos were seen by settlers in 1664–1674. It is unlikely the issue will ever be resolved, unless late reports mentioning the name alongside a physical description are rediscovered. The IUCN Red List accepts Cheke&#x27;s rationale for choosing the 1662 date, taking all subsequent reports to refer to red rails. In any case, the dodo was probably extinct by 1700, about a century after its discovery in 1598. The Dutch left Mauritius in 1710, but by then the dodo and most of the large terrestrial vertebrates there had become extinct. Even though the rareness of the dodo was reported already in the 17th century, its extinction was not recognised until the 19th century. This was partly because, for religious reasons, extinction was not believed possible until later proved so by

### test_query1492 · negative_test_query1492_00007 · PARTIAL

Windows 266421 / 613357 · Qwen rank 1 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 10

Shares distinctive appearance, literary symbolism of obsolescence and dead-as-a-dodo expression, with English additional usages and unrelated taxonomy.

Evaluation | Training
---|---
برجستگی دودو به عنوان یک گونه ناپدید گشتهٔ شناخته شده و ظاهر یگانهٔ آن به استفاده از آن در ادبیات و فرهنگ عمومی منجر شد برای نشان هر مفهوم یا نهاده‌ای که تاریخ مصرفش گذشته یا خواهد گذشت. در اصطلاح‌های انگلیسی چون «مرده چون دودو» شکل دودو بر لباس‌های ارتشیِ جزیرهٔ موریس را می‌توان دید. | Cheke suggested to one of the authors, Francois Moutou, that the fossils may have been of the Réunion solitaire, and this suggestion was published in 1995. The ibis was reassigned to the genus Threskiornis, now combined with the specific epithet &#x27; from the binomial R. solitarius. Birds of this genus are also white and black with slender beaks, fitting the old descriptions of the Réunion solitaire. No fossil remains of dodo-like birds have ever been found on the island. Cultural significance The dodo&#x27;s significance as one of the best-known extinct animals and its singular appearance led to its use in literature and popular culture as a symbol of an outdated concept or object, as in the expression &quot;dead as a dodo,&quot; which has come to mean unquestionably dead or obsolete. Similarly, the phrase &quot;to go the way of the dodo&quot; means to become extinct or obsolete, to fall out of common usage or practice, or to become a thing of the past. &quot;Dodo&quot; is also a slang term for a stupid, dull-witted person, as it was supposedly stupid and easily caught. The dodo appears frequently in works of

### test_query1492 · negative_test_query1492_00007 · PARTIAL

Windows 266421 / 613358 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 17959 passage 10

Shares dodo in literature and popular culture as representing things of the past, with separate idioms and early symbolism.

Evaluation | Training
---|---
برجستگی دودو به عنوان یک گونه ناپدید گشتهٔ شناخته شده و ظاهر یگانهٔ آن به استفاده از آن در ادبیات و فرهنگ عمومی منجر شد برای نشان هر مفهوم یا نهاده‌ای که تاریخ مصرفش گذشته یا خواهد گذشت. در اصطلاح‌های انگلیسی چون «مرده چون دودو» شکل دودو بر لباس‌های ارتشیِ جزیرهٔ موریس را می‌توان دید. | become a thing of the past. &quot;Dodo&quot; is also a slang term for a stupid, dull-witted person, as it was supposedly stupid and easily caught. The dodo appears frequently in works of popular fiction, and even before its extinction, it was featured in European literature, as symbol for exotic lands, and of gluttony, due to its apparent fatness. In 1865, the same year that George Clark started to publish reports about

### test_query1492 · negative_test_query1492_00007 · PARTIAL

Windows 266421 / 574115 · Qwen rank 3 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 15110 passage 13

Shares dodo as a cultural emblem of extinction and obsolescence and its Mauritian emblem use, with separate literature and species history details.

Evaluation | Training
---|---
برجستگی دودو به عنوان یک گونه ناپدید گشتهٔ شناخته شده و ظاهر یگانهٔ آن به استفاده از آن در ادبیات و فرهنگ عمومی منجر شد برای نشان هر مفهوم یا نهاده‌ای که تاریخ مصرفش گذشته یا خواهد گذشت. در اصطلاح‌های انگلیسی چون «مرده چون دودو» شکل دودو بر لباس‌های ارتشیِ جزیرهٔ موریس را می‌توان دید. | is a dried head, the only soft tissue of the dodo that remains today. Since then, a large amount of subfossil material has been collected on Mauritius, mostly from the Mare aux Songes swamp. The extinction of the dodo within less than a century of its discovery called attention to the previously unrecognised problem of human involvement in the disappearance of entire species. The dodo achieved widespread recognition from its role in the story of Alice&#x27;s Adventures in Wonderland, and it has since become a fixture in popular culture, often as a symbol of extinction and obsolescence. It is frequently used as a mascot on Mauritius. Taxonomy The dodo was variously declared a small ostrich, a rail, an albatross, or a vulture, by early scientists. In 1842, Danish zoologist Johannes Theodor Reinhardt proposed that dodos were ground pigeons, based on studies of a dodo skull he had discovered in the collection of the Natural History Museum of Denmark. This view was met with ridicule, but was later supported by English naturalists Hugh Edwin Strickland and Alexander Gordon Melville in

### test_query1493 · negative_test_query1493_00001 · PARTIAL

Windows 266423 / 542439 · Qwen rank 2 · Bison PARTIAL · `benchmark_chains/ctx_train3.jsonl` line 12962 passage 6

Shares Baldr&#x27;s dreams of his death and Frigg as his mother, with different protection and Loki details.

Evaluation | Training
---|---
بیشتر داستان‌های حول شخصیت بالدر، داستان مرگ او را بازگو می‌کنند: بالدر رویاهایی راجع به مرگ خودش می‌بیند و مادرش، فریگ، برای حفاظت از فرزندش در جهان دوره افتاده و از همه اشیا، موجودات و نیروهای طبیعت (از مارها، فلزات، بیماری‌ها، سموم و حتی آتش) سوگند گرفت که به پسرش آسیبی نرسانند. همه اینها سوگند یاد کردند که نوع آن‌ها هرگز به بالدر آسیب نرسانده و در آسیب زدن به او نقشی نیز نداشته باشند. | a strong association with death; Odin is portrayed as the ruler of Valhalla, where valkyries carry half of those slain in battle. Odin&#x27;s wife is the powerful goddess Frigg who can see the future but tells no one, and together they have a beloved son, Baldr. After a series of dreams had by Baldr of his impending death, his death is engineered by Loki, and Baldr thereafter resides

### test_query1495 · negative_test_query1495_00000 · PARTIAL

Windows 266439 / 1604420 · Qwen rank 1 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 22307 passage 14

Shares Ukrainian feminist FEMEN, topless protest against sexual exploitation and religion, with distinct membership and current base.

Evaluation | Training
---|---
فمن مشهور به زنان با سینه‌های برهنه نام یکی از گروه‌های فمینیستی در اوکراین می‌باشد که دارای بیش از صد عضو می‌باشد. این گروه که در سال ۲۰۰۸ تشکیل شده‌است، با انجام تظاهرات برای رسیدن به اهداف خود در تلاش است. این گروه اهداف خود را در مبارزه با هر سه جنبه پدرسالاری و مردسالاری، یعنی استفاده ابزاری و جنسی از زنان، دیکتاتوری و مذهب می‌داند. اعضای این گروه در تظاهرات خود را به صورت برهنه و نیمه برهنه درمی‌آورند. | Femen (stylized in all caps; Russian and Ukrainian: Фемен, Belarusian: Фэмэн) is a Ukrainian radical feminist activist group whose goal is to protect women&#x27;s rights. The organization became internationally known for organizing controversial topless protests against sex tourism, religious institutions, sexism, homophobia, and other social, national, and international topics. Founded in Ukraine, the group is now based in France. Femen describes its ideology as being &quot;sextremism, atheism and feminism&quot;.

### test_query1495 · negative_test_query1495_00000 · PARTIAL

Windows 266439 / 1279063 · Qwen rank 2 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 2728 passage 10

Shares FEMEN&#x27;s 2008 founding and topless protests as its signature, with additional social media dispute and Persian goals.

Evaluation | Training
---|---
فمن مشهور به زنان با سینه‌های برهنه نام یکی از گروه‌های فمینیستی در اوکراین می‌باشد که دارای بیش از صد عضو می‌باشد. این گروه که در سال ۲۰۰۸ تشکیل شده‌است، با انجام تظاهرات برای رسیدن به اهداف خود در تلاش است. این گروه اهداف خود را در مبارزه با هر سه جنبه پدرسالاری و مردسالاری، یعنی استفاده ابزاری و جنسی از زنان، دیکتاتوری و مذهب می‌داند. اعضای این گروه در تظاهرات خود را به صورت برهنه و نیمه برهنه درمی‌آورند. | a fundamentalistas islâmicos”, acrescentou. O grupo anunciou que apelou à empresa para que devolva seu principal “alto-falante”. “Zukerberg (referindo-se ao fundador da rede social, Mark Zukerberg), o Femen não é pornografia”, disseram no comunicado. Mais tarde, a página do braço francês do movimento anunciava: “Voltamos. Nossos seios nus não são pornográficos, são políticos. Nossos corpos não são obscenos. A obscenidade está nos sues olhos.” Os seios, no entanto, apareciam com a imagem distorcida. Não está claro se a medida de alterar as fotos foi adotada pelo grupo ou pelo Facebook. A principal página do grupo, no entanto, ainda estava bloqueada. A polêmica em torno Femen não é nova, uma vez que seus protestos provocaram várias reações nos últimos anos. O grupo, fundado em 2008, tornou-se conhecido por seus atos de protesto, tendo como marca principal os seios à mostra.

### test_query1495 · negative_test_query1495_00000 · PARTIAL

Windows 266439 / 690567 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 219 passage 3

Shares Ukrainian FEMEN founded in 2008, protests against sexual exploitation and topless activism, with different biography and aims.

Evaluation | Training
---|---
فمن مشهور به زنان با سینه‌های برهنه نام یکی از گروه‌های فمینیستی در اوکراین می‌باشد که دارای بیش از صد عضو می‌باشد. این گروه که در سال ۲۰۰۸ تشکیل شده‌است، با انجام تظاهرات برای رسیدن به اهداف خود در تلاش است. این گروه اهداف خود را در مبارزه با هر سه جنبه پدرسالاری و مردسالاری، یعنی استفاده ابزاری و جنسی از زنان، دیکتاتوری و مذهب می‌داند. اعضای این گروه در تظاهرات خود را به صورت برهنه و نیمه برهنه درمی‌آورند. | Oksana Shachko (Ukrainian: Оксана Шачко ; born Khmelnytskyi 31 January 1987) is a Ukrainian artist and activist with FEMEN. She was one of the founders of FEMEN in April 2008, along with Anna Hutsol and Alexandra Shevchenko. Shachko had been born in Khmelnytskyi but had moved to Kiev. FEMEN initially protested about issues affecting women students, but rapidly moved on to demonstrating against the sexual exploitation of Ukrainian women. and against sex tourism in 2008. Initially Femen gained attention by demonstrating while dressed in underwear: however, in August 2009 Shachko bared her breasts at a protest in Kiev. Since then FEMEN activists have regularly protested ‘topless’, and broadened their agenda to women&#x27;s rights and civil rights in Ukraine and around the world. Shachko co-operated with French writer Galia Ackerman who produced a history of &#x27;FEMEN&#x27; which was published by Calmann-Lévy in 2013.

### test_query1495 · negative_test_query1495_00001 · PARTIAL

Windows 266440 / 690567 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 219 passage 3

Shares FEMEN&#x27;s April 2008 founding involving Anna Hutsol and opposition to sexual exploitation, with distinct founders and documentary history.

Evaluation | Training
---|---
باور بر این است که آنا هاتسل بعد از آگاه شدن از اتفاقاتی که برای زنان اوکراینی افتاد، که در آن آنها را با وعده رفتن به خارج گول‌می‌زنند و از آنها سوء استفاده جنسی می‌کردند، جنبش فمن را در ۱۰ آوریل ۲۰۰۸ به وجود آورد؛ با این حال طبق مستندی که توسط Kitty Green در سال ۲۰۱۳ با نام اوکراین فاحشه‌خانه نیست تولید شد، فمن توسط Viktor Sviatsky تأسیس شده‌است. در سپتامبر ۲۰۱۳، اینا شوچنکو در پاسخ به این مستند اعلام کرد که Sviatsky «رهبری جنبش را خیلی وقت پیش بر عهده داشت… ما این را قبول کردیم زیرا نمی‌دانستیم چگونه مقاومت کنیم و با آن مبارزه کنیم… این وقتی است که تصمیم گرفتم اوکراین را ترک کنم و در فرانسه یک فمن جدید بنا کنم». Inna | Oksana Shachko (Ukrainian: Оксана Шачко ; born Khmelnytskyi 31 January 1987) is a Ukrainian artist and activist with FEMEN. She was one of the founders of FEMEN in April 2008, along with Anna Hutsol and Alexandra Shevchenko. Shachko had been born in Khmelnytskyi but had moved to Kiev. FEMEN initially protested about issues affecting women students, but rapidly moved on to demonstrating against the sexual exploitation of Ukrainian women. and against sex tourism in 2008. Initially Femen gained attention by demonstrating while dressed in underwear: however, in August 2009 Shachko bared her breasts at a protest in Kiev. Since then FEMEN activists have regularly protested ‘topless’, and broadened their agenda to women&#x27;s rights and civil rights in Ukraine and around the world. Shachko co-operated with French writer Galia Ackerman who produced a history of &#x27;FEMEN&#x27; which was published by Calmann-Lévy in 2013.

### test_query1495 · negative_test_query1495_00002 · PARTIAL

Windows 266442 / 690567 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 219 passage 3

Shares provocative early clothing and Shachko&#x27;s August 2009 Kyiv topless protest becoming a signature, with different other protests and history.

Evaluation | Training
---|---
در ابتدا فمن به وسیله تظاهرات با لباسهای کوتاه و تحریک آمیز توجهات را به خود جلب کرد. به عنوان مثال در ۲۱ سپتامبر ۲۰۰۸، ۱۲ تن از اعضا به صورت پرستارانی با لباس‌های سکسی و آرایش به هم ریخته و کفش‌های صورتی پاشنه بلند در جلوی سفارت ترکیه تجمع کردند. در ۲۴ اوت ۲۰۰۹ در راهپیمایی سالگرد استقلال اوکراین Oksana Shachko با سینه‌های برهنه ظاهر شد. از آنجا که این رویکرد منجر به شهرت گروه شد، به سرعت تبدیل به نماد آن شد. در حالیکه اکثر اعتراضات به برهنه کردن سینه‌ها محدود می‌شوند، در اکتبر ۲۰۱۰، Shachko به نشانه اعتراض به کمبود توالت عمومی در کیف با باسن برهنه خود را در یک توالت حبس کرد و چهار نفر از اعضای گروه اعتراض مشابهی | Oksana Shachko (Ukrainian: Оксана Шачко ; born Khmelnytskyi 31 January 1987) is a Ukrainian artist and activist with FEMEN. She was one of the founders of FEMEN in April 2008, along with Anna Hutsol and Alexandra Shevchenko. Shachko had been born in Khmelnytskyi but had moved to Kiev. FEMEN initially protested about issues affecting women students, but rapidly moved on to demonstrating against the sexual exploitation of Ukrainian women. and against sex tourism in 2008. Initially Femen gained attention by demonstrating while dressed in underwear: however, in August 2009 Shachko bared her breasts at a protest in Kiev. Since then FEMEN activists have regularly protested ‘topless’, and broadened their agenda to women&#x27;s rights and civil rights in Ukraine and around the world. Shachko co-operated with French writer Galia Ackerman who produced a history of &#x27;FEMEN&#x27; which was published by Calmann-Lévy in 2013.

### test_query1497 · negative_test_query1497_00005 · PARTIAL

Windows 266462 / 707531 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 2168 passage 2

Shares turbulence as irregular fluctuating flow, with distinct three-dimensional rotation and laminar comparison.

Evaluation | Training
---|---
آشفتگی یک پدیده سه بعدی و دورانی است و زمانی اتفاق می‌افتد که جریان دارای نوسانات نامنظم و ناپایدار سه بعدی باشد. | Turbulence or turbulent flow is a flow regime in fluid dynamics characterized by chaotic changes in pressure and flow velocity. It is in contrast to a laminar flow regime, which occurs when a fluid flows in parallel layers, with no disruption between those layers.

### test_query1497 · negative_test_query1497_00006 · PARTIAL

Windows 266463 / 707536 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_hpq.jsonl` line 2168 passage 7

Shares weak viscosity influence at large scales and strong influence at small scales, with added Taylor scale terminology and mechanism.

Evaluation | Training
---|---
مقیاس‌های بزرگ آشفتگی در عددهای رینولدز بالا تحت تأثیر گرانروی نیستند. اما اندازه کوچک‌ترین مقیاس‌ها توسط گرانروی تعیین می‌شود. | The Taylor microscale, which is sometimes called the turbulence length scale, is a length scale used to characterize a turbulent fluid flow. This microscale is named after Geoffrey Ingram Taylor. The Taylor microscale is the intermediate length scale at which fluid viscosity significantly affects the dynamics of turbulent eddies in the flow. This length scale is traditionally applied to turbulent flow which can be characterized by a Kolmogorov spectrum of velocity fluctuations. In such a flow, length scales which are larger than the Taylor microscale are not strongly affected by viscosity. These larger length scales in the flow are generally referred to as the inertial range. Below the Taylor microscale the turbulent motions are subject to strong viscous forces and kinetic energy is dissipated into heat. These shorter length scale motions are generally termed the dissipation range.

### test_query1498 · negative_test_query1498_00006 · DIFFERENT

Windows 266471 / 1483968 · Qwen rank 2 · Bison PARTIAL · `wikipedia_chains/ctx_wtrain.jsonl` line 4032 passage 8

Different goddesses with generic sun and fertility associations.

Evaluation | Training
---|---
گون ئانا: ایزدبانوی خورشید یا خورشید-مادر، ایزدبانوی زندگی، باروری، گرما و سلامتی است و در آسمان هفتم زندگی می‌کند. | Áine () is an Irish goddess of summer, wealth and sovereignty. She is associated with midsummer and the sun, and is sometimes represented by a red mare. She is the daughter of Egobail, the sister of Aillen and/or Fennen, and is claimed as an ancestor by multiple Irish families. As the goddess associated with fertility, she has command over crops and animals and is also associated with agriculture.

### test_query1499 · negative_test_query1499_00006 · PARTIAL

Windows 266480 / 1407082 · Qwen rank 2 · Bison PARTIAL · `rerank_set/ctx_rrfull.jsonl` line 38113 passage 13

Shares insects as principal plant pests and mites, other arthropods and rodents, with wider Polish pest details.

Evaluation | Training
---|---
آفات گیاهی نیز مشتمل بر رده‌ بندپایان می‌باشند که مهم‌ترین آفات گیاهی که حشرات می‌باشند، در این رده قرار دارند و پس از آن‌ها کنه‌ها و دیگر بندپایان به گیاهان خسارت وارد می‌سازند. برخی از مهره‌داران نیز مانند جوندگانی مانند موش‌ها و خرگوش‌ها نیز جزء آفات گیاهی به‌شمار می‌آیند. | Do szkodników należą zwierzęta uszkadzające rośliny uprawne oraz zbiory tych roślin przechowywane w magazynach, spichrzach, zakładach przetwórczych, uszkadzające drzewa, krzewy leśne i parkowe, materiały drewnopochodne, materiały tekstylne, książki i całe księgozbiory, produkty spożywcze itd. Do szkodników należą niektóre gatunki nicieni, ślimaków, wijów, roztoczy oraz owadów (grupa najliczniejsza), a z kręgowców głównie gryzonie. Szkodniki oprócz oczywistych szkód jakie wywołują, to znaczy oprócz uszkadzania i zniekształcania różnorodnych części roślin i w efekcie znacznego często obniżenia plonu (nierzadko powodują zamieranie roślin), przenoszą czasem również czynniki chorobotwórcze – szkodliwe wirusy, bakterie lub grzyby. Za masowe pojawianie się szkodników odpowiedzialna jest w dużym stopniu uprawa jednego gatunku rośliny na dużej powierzchni (monokultura), a także intensyfikacja rolnictwa. Jest zwierzęciem synatropijnym, tj. żyjącym przede wszystkim w osiedlach ludzkich. Zasiedla zazwyczaj niższe części budynków,

### test_query150 · negative_test_query150_00001 · PARTIAL

Windows 254235 / 1094225 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 558 passage 10

Shares containers improving portability and productivity for software developers and operations, with separate reusable components and recovery applications.

Evaluation | Training
---|---
داکر طراحی شده‌است تا هم به توسعه‌دهندگان نرم‌افزارها سود برساند و هم به مدیران سیستم‌ها. و امروزه به یکی از ابزارهای مهم DevOps تبدیل شده‌است. داکر باعث می‌شود که توسعه‌دهندگان تمرکز خود را روی نوشتن کد بگذارند و نگران این نباشند که در نهایت قرار است اپلیکیشن آن‌ها روی چه سیستمی اجرا شود. همچنین به آن‌ها کمک می‌کند که پروژه خود را با استفاده از برنامه‌های از پیش طراحی شده در کانتینرها آغاز کنند که به عنوان بخشی از اپلیکیشن آن‌ها استفاده خواهد شد. ضمناً باعث انعطاف عمل تیم عملیات (Operation) شده و نیاز به سیستم‌های مورد نیاز را کم‌تر می‌کند. | Para quem desenvolve softwares conhece o desafio de portar aplicativos em diferentes sabores de Linux e ambientes de provedores de Cloud Computing. A virtualização de servidores atende as necessidades do pessoal da operação, porém não facilita a vida dos desenvolvedores que precisam conviver com diferentes padrões. A tecnologia de containers, que não é nova, está resolvendo o problema e aumentando a produtividade das equipes de desenvolvimento e operações. Permite melhores soluções de DRP (Disaster Recovery Plan) e migrações de provedores de Cloud Computing. Facilita, inclusive a contratação de desenvolvedores com experiência em diferentes instalações.Continue a ler »Virtualização e Containers: tecnologias complementares?

### test_query150 · negative_test_query150_00002 · PARTIAL

Windows 254236 / 1094133 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_rrfull20b.jsonl` line 551 passage 3

Shares isolated containers permitting repeatable deployment on differing hosts, with additional hardware, kernel and virtualization details.

Evaluation | Training
---|---
کانتینر، یک واحد استاندارد نرم‌افزار است که کدها و تمام نیازمندی‌های آن را جهت اجرا و توسعه اپلیکیشن‌ها، تجمیع می‌کند و باعث می‌شود که این اجرا به‌طور سریع و قابل اعتماد انجام شود. کانتینرها، نرم‌افزار را از محیط خودش ایزوله می‌کنند و اطمینان می‌دهند که علی‌رغم تفاوت‌های احتمالی در سیستم‌های میزبان، نرم‌افزار به طرز مشابه و یکسان اجرا خواهد شد. | rte réseau, etc.), un conteneur permet de faire fonctionner une application au sein d’un environnement isolé où la couche hardware utilisée correspond à celle de la machine hôte du conteneur, mais également où le kernel de la machine hôte est partagé par tous les conteneurs en cours d’exécution. L’idée est de proposer un environnement d’exécution isolé sans payer le coût lié à l’hébergement d’une VM, et ainsi de parvenir à héberger un nombre beaucoup plus important d’applicatifs isolés au sein d’une machine hôte. Les containers permettent également d’avoir une grande souplesse au sujet du type de déploiement que pouvez effectué. Déployer votre application sur un serveur physique, dans une VM, ou encore sur le Cloud se fait de manière extrêmement simple puisqu’il vous suffit de déployer votre conteneur où vous le souhaitez pour avoir une application fonctionnelle, sans réinstallation logicielle, ni paramétrage. Différents niveaux d’isolations sont proposés sous Windows Server 2016. Les conteneurs Windows

### test_query150 · negative_test_query150_00002 · PARTIAL

Windows 254236 / 634804 · Qwen rank 3 · Bison PARTIAL · `final_mix/train/ctx_cm8k.jsonl` line 2166 passage 7

Shares packing software dependencies into isolated environments for consistent operation across compatible hosts, with separate kernel requirements.

Evaluation | Training
---|---
کانتینر، یک واحد استاندارد نرم‌افزار است که کدها و تمام نیازمندی‌های آن را جهت اجرا و توسعه اپلیکیشن‌ها، تجمیع می‌کند و باعث می‌شود که این اجرا به‌طور سریع و قابل اعتماد انجام شود. کانتینرها، نرم‌افزار را از محیط خودش ایزوله می‌کنند و اطمینان می‌دهند که علی‌رغم تفاوت‌های احتمالی در سیستم‌های میزبان، نرم‌افزار به طرز مشابه و یکسان اجرا خواهد شد. | Assistant: Docker containers are designed to provide isolation and portability, but they cannot fundamentally change the underlying host operating system. Containers share the host&#x27;s kernel and some resources, so they cannot run software that is fundamentally incompatible with the host OS. However, containers can modify their environment to some extent within the boundaries set by the host OS. Docker allows you to specify the container&#x27;s runtime environment, including the installed libraries, software versions, and configurations. This allows you to create an environment that is compatible with the software you want to run within the container. By using containerization, you can package and isolate the required software and dependencies, ensuring that they function reliably within the container despite potential incompatibility or differences with the host OS. This approach offers a degree of flexibility and allows you to run different software stacks within separate containers on the same host. It&#x27;s important to note …

### test_query150 · negative_test_query150_00003 · PARTIAL

Windows 254237 / 634804 · Qwen rank 1 · Bison PARTIAL · `final_mix/train/ctx_cm8k.jsonl` line 2166 passage 7

Shares containers bundling runtime, libraries and configuration for reliable isolated operation, with separate filesystem and host kernel details.

Evaluation | Training
---|---
کانتینرهای داکر قسمتی از نرم‌افزار را در یک سیستم فایل کامل تعبیه می‌کند. به صورتی که شامل هر آنچه جهت اجرا شدن (مانند کد زمان اجرا، ابزارهای سیستم و تنظیمات سیستم) لازم است و هر آنچه که می‌تواند بر روی یک سرور نصب شود می‌باشد. این امر اجرای برنامه را به صورت ثابت در هر نوع محیطی تضمین می‌کند. | Assistant: Docker containers are designed to provide isolation and portability, but they cannot fundamentally change the underlying host operating system. Containers share the host&#x27;s kernel and some resources, so they cannot run software that is fundamentally incompatible with the host OS. However, containers can modify their environment to some extent within the boundaries set by the host OS. Docker allows you to specify the container&#x27;s runtime environment, including the installed libraries, software versions, and configurations. This allows you to create an environment that is compatible with the software you want to run within the container. By using containerization, you can package and isolate the required software and dependencies, ensuring that they function reliably within the container despite potential incompatibility or differences with the host OS. This approach offers a degree of flexibility and allows you to run different software stacks within separate containers on the same host. It&#x27;s important to note …
