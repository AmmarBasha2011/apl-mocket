"""مولّد تلقائياً — مكتبة mocket لـ APL.

مكتبة mocket للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mocket، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOCKET_FUNCS = {
    "موكيت_بلوجينس_بوك_موك_ينجين_موكيت_بوك_ينتري": "mocket.plugins.pook_mock_engine.MocketPookEntry",
    "موكيت_بلوجينس_بوك_موك_ينجين_موكيت_بوك_ينتري_سينجل_ريجيستير": "mocket.plugins.pook_mock_engine.MocketPookEntry.single_register",
    "موكيت_بلوجينس_بوك_موك_ينجين_موكيت_بوك_ينتري_كان_هاندل": "mocket.plugins.pook_mock_engine.MocketPookEntry.can_handle",
    "موكيت_بلوجينس_بوك_موك_ينجين_موكيت_ينجين": "mocket.plugins.pook_mock_engine.MocketEngine",
    "موكيت_بلوجينس_هتبريتي_ريجيستير_وري": "mocket.plugins.httpretty.register_uri",
    "موكيت_بلوجينس_هتبريتي_ريسبونس": "mocket.plugins.httpretty.Response",
    "موكيت_بلوجينس_هتبريتي_ريسبونس_جلب_بروتوكول_بيانات": "mocket.plugins.httpretty.Response.get_protocol_data",
    "موكيت_بلوجينس_هتبريتي_ريسبونس_ضبط_أساس_هيديرس": "mocket.plugins.httpretty.Response.set_base_headers",
    "موكيت_بلوجينس_هتبريتي_ريسبونس_ضبط_يكسترا_هيديرس": "mocket.plugins.httpretty.Response.set_extra_headers",
    "موكيت_بلوجينس_هتبريتي_ريسبونس_وريجينال_ضبط_أساس_هيديرس": "mocket.plugins.httpretty.Response.original_set_base_headers",
    "موكيت_بلوجينس_هتبريتي_ريكويست": "mocket.plugins.httpretty.Request",
    "موكيت_بلوجينس_هتبريتي_موكيت_HTT_بريتي": "mocket.plugins.httpretty.MocketHTTPretty",
    "موكيت_بلوجينس_هتبريتي_هتبريتيفير_هيديرس": "mocket.plugins.httpretty.httprettifier_headers",
    "موكيت_بلوجينس_هتبريتي_ينتري": "mocket.plugins.httpretty.Entry",
    "موكيت_بلوجينس_يوهتب_كونيكتور_موكيت_TCP_كونيكتور": "mocket.plugins.aiohttp_connector.MocketTCPConnector",
    "موكيت_ديكوراتورس_اسينك_موكيت_غلاف": "mocket.decorators.async_mocket.wrapper",
    "موكيت_ديكوراتورس_موكيتيزير_غلاف": "mocket.decorators.mocketizer.wrapper",
    "موكيت_ديكوراتورس_موكيتيزير_موكيتيزير": "mocket.decorators.mocketizer.Mocketizer",
    "موكيت_ديكوراتورس_موكيتيزير_موكيتيزير_تشيك_اند_استدعاء": "mocket.decorators.mocketizer.Mocketizer.check_and_call",
    "موكيت_ديكوراتورس_موكيتيزير_موكيتيزير_فاكتوري": "mocket.decorators.mocketizer.Mocketizer.factory",
    "موكيت_ديكوراتورس_موكيتيزير_موكيتيزير_يكسيت": "mocket.decorators.mocketizer.Mocketizer.exit",
    "موكيت_ديكوراتورس_موكيتيزير_موكيتيزير_ينتير": "mocket.decorators.mocketizer.Mocketizer.enter",
    "موكيت_ريكوردينج_موكيت_ريكورد": "mocket.recording.MocketRecord",
    "موكيت_ريكوردينج_موكيت_ريكورد_ستوراج": "mocket.recording.MocketRecordStorage",
    "موكيت_ريكوردينج_موكيت_ريكورد_ستوراج_بوت_ريكورد": "mocket.recording.MocketRecordStorage.put_record",
    "موكيت_ريكوردينج_موكيت_ريكورد_ستوراج_جلب_ريكورد": "mocket.recording.MocketRecordStorage.get_record",
    "موكيت_ريكوردينج_موكيت_ريكورد_ستوراج_جلب_ريكوردس": "mocket.recording.MocketRecordStorage.get_records",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت": "mocket.ssl.socket.MocketSSLSocket",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_اقرأ": "mocket.ssl.socket.MocketSSLSocket.read",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_اكتب": "mocket.ssl.socket.MocketSSLSocket.write",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_جيتبيرسيرت": "mocket.ssl.socket.MocketSSLSocket.getpeercert",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_دو_هاندشاك": "mocket.ssl.socket.MocketSSLSocket.do_handshake",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_سيبير": "mocket.ssl.socket.MocketSSLSocket.ciper",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_كومبريسيون": "mocket.ssl.socket.MocketSSLSocket.compression",
    "موكيت_سل_سوكيت_موكيت_SSL_سوكيت_ونوراب": "mocket.ssl.socket.MocketSSLSocket.unwrap",
    "موكيت_سل_كونتيكست_موك_وراب_سوكيت": "mocket.ssl.context.mock_wrap_socket",
    "موكيت_سل_كونتيكست_موكيت_SSL_كونتيكست": "mocket.ssl.context.MocketSSLContext",
    "موكيت_سل_كونتيكست_موكيت_SSL_كونتيكست_وراب_بيو": "mocket.ssl.context.MocketSSLContext.wrap_bio",
    "موكيت_سل_كونتيكست_موكيت_SSL_كونتيكست_وراب_سوكيت": "mocket.ssl.context.MocketSSLContext.wrap_socket",
    "موكيت_سوكيت_موك_إنشاء_كونيكتيون": "mocket.socket.mock_create_connection",
    "موكيت_سوكيت_موك_جيتادرينفو": "mocket.socket.mock_getaddrinfo",
    "موكيت_سوكيت_موك_جيثوستبينام": "mocket.socket.mock_gethostbyname",
    "موكيت_سوكيت_موك_جيثوستنام": "mocket.socket.mock_gethostname",
    "موكيت_سوكيت_موك_سوكيتبير": "mocket.socket.mock_socketpair",
    "موكيت_سوكيت_موك_ينيت_بتون": "mocket.socket.mock_inet_pton",
    "موكيت_سوكيت_موكيت_سوكيت": "mocket.socket.MocketSocket",
    "موكيت_سوكيت_موكيت_سوكيت_أغلق": "mocket.socket.MocketSocket.close",
    "موكيت_سوكيت_موكيت_سوكيت_اكسيبت": "mocket.socket.MocketSocket.accept",
    "موكيت_سوكيت_موكيت_سوكيت_جلب_ينتري": "mocket.socket.MocketSocket.get_entry",
    "موكيت_سوكيت_موكيت_سوكيت_جيتبلوكينج": "mocket.socket.MocketSocket.getblocking",
    "موكيت_سوكيت_موكيت_سوكيت_جيتبيرنام": "mocket.socket.MocketSocket.getpeername",
    "موكيت_سوكيت_موكيت_سوكيت_جيتسوكنام": "mocket.socket.MocketSocket.getsockname",
    "موكيت_سوكيت_موكيت_سوكيت_جيتسوكوبت": "mocket.socket.MocketSocket.getsockopt",
    "موكيت_سوكيت_موكيت_سوكيت_جيتيمياوت": "mocket.socket.MocketSocket.gettimeout",
    "موكيت_سوكيت_موكيت_سوكيت_ريكف": "mocket.socket.MocketSocket.recv",
    "موكيت_سوكيت_موكيت_سوكيت_ريكف_ينتو": "mocket.socket.MocketSocket.recv_into",
    "موكيت_سوكيت_موكيت_سوكيت_ريكفروم": "mocket.socket.MocketSocket.recvfrom",
    "موكيت_سوكيت_موكيت_سوكيت_ريكفروم_ينتو": "mocket.socket.MocketSocket.recvfrom_into",
    "موكيت_سوكيت_موكيت_سوكيت_ريكفمسج": "mocket.socket.MocketSocket.recvmsg",
    "موكيت_سوكيت_موكيت_سوكيت_ريكفمسج_ينتو": "mocket.socket.MocketSocket.recvmsg_into",
    "موكيت_سوكيت_موكيت_سوكيت_سيتبلوكينج": "mocket.socket.MocketSocket.setblocking",
    "موكيت_سوكيت_موكيت_سوكيت_سيتسوكوبت": "mocket.socket.MocketSocket.setsockopt",
    "موكيت_سوكيت_موكيت_سوكيت_سيتيمياوت": "mocket.socket.MocketSocket.settimeout",
    "موكيت_سوكيت_موكيت_سوكيت_سيند": "mocket.socket.MocketSocket.send",
    "موكيت_سوكيت_موكيت_سوكيت_سيندال": "mocket.socket.MocketSocket.sendall",
    "موكيت_سوكيت_موكيت_سوكيت_سيندتو": "mocket.socket.MocketSocket.sendto",
    "موكيت_سوكيت_موكيت_سوكيت_سيندمسج": "mocket.socket.MocketSocket.sendmsg",
    "موكيت_سوكيت_موكيت_سوكيت_صحيح_سيندال": "mocket.socket.MocketSocket.true_sendall",
    "موكيت_سوكيت_موكيت_سوكيت_فيلينو": "mocket.socket.MocketSocket.fileno",
    "موكيت_سوكيت_موكيت_سوكيت_كونيكت": "mocket.socket.MocketSocket.connect",
    "موكيت_سوكيت_موكيت_سوكيت_ماكيفيل": "mocket.socket.MocketSocket.makefile",
    "موكيت_كومبات_دو_ث_ماجيك": "mocket.compat.do_the_magic",
    "موكيت_كومبات_ديكود_فروم_بايتات": "mocket.compat.decode_from_bytes",
    "موكيت_كومبات_شسبليت": "mocket.compat.shsplit",
    "موكيت_كومبات_ينكود_إلى_بايتات": "mocket.compat.encode_to_bytes",
    "موكيت_موكس_موكريديس_ريديسيزير": "mocket.mocks.mockredis.Redisizer",
    "موكيت_موكس_موكريديس_ريديسيزير_توكينس": "mocket.mocks.mockredis.Redisizer.tokens",
    "موكيت_موكس_موكريديس_ريديسيزير_خطأ": "mocket.mocks.mockredis.Redisizer.error",
    "موكيت_موكس_موكريديس_ريديسيزير_ريديسيز": "mocket.mocks.mockredis.Redisizer.redisize",
    "موكيت_موكس_موكريديس_ريديسيزير_كوماند": "mocket.mocks.mockredis.Redisizer.command",
    "موكيت_موكس_موكريديس_ريسبونس": "mocket.mocks.mockredis.Response",
    "موكيت_موكس_موكريديس_ريكويست": "mocket.mocks.mockredis.Request",
    "موكيت_موكس_موكريديس_ينتري": "mocket.mocks.mockredis.Entry",
    "موكيت_موكس_موكريديس_ينتري_ريجيستير": "mocket.mocks.mockredis.Entry.register",
    "موكيت_موكس_موكريديس_ينتري_ريجيستير_ريسبونس": "mocket.mocks.mockredis.Entry.register_response",
    "موكيت_موكس_موكريديس_ينتري_ريجيستير_ريسبونسيس": "mocket.mocks.mockredis.Entry.register_responses",
    "موكيت_موكس_موكريديس_ينتري_كان_هاندل": "mocket.mocks.mockredis.Entry.can_handle",
    "موكيت_موكس_موكهتب_ريسبونس": "mocket.mocks.mockhttp.Response",
    "موكيت_موكس_موكهتب_ريسبونس_جلب_بروتوكول_بيانات": "mocket.mocks.mockhttp.Response.get_protocol_data",
    "موكيت_موكس_موكهتب_ريسبونس_ضبط_أساس_هيديرس": "mocket.mocks.mockhttp.Response.set_base_headers",
    "موكيت_موكس_موكهتب_ريسبونس_ضبط_يكسترا_هيديرس": "mocket.mocks.mockhttp.Response.set_extra_headers",
    "موكيت_موكس_موكهتب_ريكويست": "mocket.mocks.mockhttp.Request",
    "موكيت_موكس_موكهتب_ريكويست_أضف_بيانات": "mocket.mocks.mockhttp.Request.add_data",
    "موكيت_موكس_موكهتب_ريكويست_بودي": "mocket.mocks.mockhttp.Request.body",
    "موكيت_موكس_موكهتب_ريكويست_كويريسترينج": "mocket.mocks.mockhttp.Request.querystring",
    "موكيت_موكس_موكهتب_ريكويست_مسار": "mocket.mocks.mockhttp.Request.path",
    "موكيت_موكس_موكهتب_ريكويست_ميثود": "mocket.mocks.mockhttp.Request.method",
    "موكيت_موكس_موكهتب_ريكويست_هيديرس": "mocket.mocks.mockhttp.Request.headers",
    "موكيت_موكس_موكهتب_ينتري": "mocket.mocks.mockhttp.Entry",
    "موكيت_موكس_موكهتب_ينتري_ريجيستير": "mocket.mocks.mockhttp.Entry.register",
    "موكيت_موكس_موكهتب_ينتري_سينجل_ريجيستير": "mocket.mocks.mockhttp.Entry.single_register",
    "موكيت_موكس_موكهتب_ينتري_كان_هاندل": "mocket.mocks.mockhttp.Entry.can_handle",
    "موكيت_موكس_موكهتب_ينتري_كوليكت": "mocket.mocks.mockhttp.Entry.collect",
    "موكيت_موكيت_موكيت": "mocket.mocket.Mocket",
    "موكيت_موكيت_موكيت_آخر_ريكويست": "mocket.mocket.Mocket.last_request",
    "موكيت_موكيت_موكيت_احذف_آخر_ريكويست": "mocket.mocket.Mocket.remove_last_request",
    "موكيت_موكيت_موكيت_اسيرت_فيل_يف_ينتريس_نوت_سيرفيد": "mocket.mocket.Mocket.assert_fail_if_entries_not_served",
    "موكيت_موكيت_موكيت_بيب_وسيس_بيانات": "mocket.mocket.Mocket.pipe_uses_data",
    "موكيت_موكيت_موكيت_جلب_بيندينج_ريدابليس": "mocket.mocket.Mocket.get_pending_readables",
    "موكيت_موكيت_موكيت_جلب_ترويسوكيت_ريكوردينج_دير": "mocket.mocket.Mocket.get_truesocket_recording_dir",
    "موكيت_موكيت_موكيت_جلب_زوج": "mocket.mocket.Mocket.get_pair",
    "موكيت_موكيت_موكيت_جلب_ناميسباك": "mocket.mocket.Mocket.get_namespace",
    "موكيت_موكيت_موكيت_جلب_ينتري": "mocket.mocket.Mocket.get_entry",
    "موكيت_موكيت_موكيت_جلب_يو": "mocket.mocket.Mocket.get_io",
    "موكيت_موكيت_موكيت_ديسابل": "mocket.mocket.Mocket.disable",
    "موكيت_موكيت_موكيت_ريجيستير": "mocket.mocket.Mocket.register",
    "موكيت_موكيت_موكيت_ريسيت": "mocket.mocket.Mocket.reset",
    "موكيت_موكيت_موكيت_ريكويست_قائمة": "mocket.mocket.Mocket.request_list",
    "موكيت_موكيت_موكيت_ضبط_بيب_وسيس_بيانات": "mocket.mocket.Mocket.set_pipe_uses_data",
    "موكيت_موكيت_موكيت_ضبط_بيندينج_ريدابليس": "mocket.mocket.Mocket.set_pending_readables",
    "موكيت_موكيت_موكيت_ضبط_زوج": "mocket.mocket.Mocket.set_pair",
    "موكيت_موكيت_موكيت_ضبط_يو": "mocket.mocket.Mocket.set_io",
    "موكيت_موكيت_موكيت_كوليكت": "mocket.mocket.Mocket.collect",
    "موكيت_موكيت_موكيت_يملك_ريكويستس": "mocket.mocket.Mocket.has_requests",
    "موكيت_موكيت_موكيت_ينابل": "mocket.mocket.Mocket.enable",
    "موكيت_وتيلس_جلب_موكيتيز": "mocket.utils.get_mocketize",
    "موكيت_وتيلس_موكيتيز_مزخرف": "mocket.utils.MocketizeDecorator",
    "موكيت_وتيلس_هيكسدومب": "mocket.utils.hexdump",
    "موكيت_وتيلس_هيكسلود": "mocket.utils.hexload",
    "موكيت_ورليب_3_موك_سل_وراب_سوكيت": "mocket.urllib3.mock_ssl_wrap_socket",
    "موكيت_ورليب_3_موك_طابق_هوستنام": "mocket.urllib3.mock_match_hostname",
    "موكيت_يكسيبتيونس_صارم_موكيت_استثناء": "mocket.exceptions.StrictMocketException",
    "موكيت_يكسيبتيونس_موكيت_استثناء": "mocket.exceptions.MocketException",
    "موكيت_ينتري_موكيت_ينتري": "mocket.entry.MocketEntry",
    "موكيت_ينتري_موكيت_ينتري_جلب_ريسبونس": "mocket.entry.MocketEntry.get_response",
    "موكيت_ينتري_موكيت_ينتري_كان_هاندل": "mocket.entry.MocketEntry.can_handle",
    "موكيت_ينتري_موكيت_ينتري_كوليكت": "mocket.entry.MocketEntry.collect",
    "موكيت_ينجيكت_ديسابل": "mocket.inject.disable",
    "موكيت_ينجيكت_ينابل": "mocket.inject.enable",
    "موكيت_يو_موكيت_سوكيت_IO": "mocket.io.MocketSocketIO",
    "موكيت_يو_موكيت_سوكيت_IO_اكتب": "mocket.io.MocketSocketIO.write",
}

MOCKET_CONSTS = {
    "موكيت_بلوجينس_هتبريتي_GET": "mocket.plugins.httpretty.GET",
    "موكيت_بلوجينس_هتبريتي_HEAD": "mocket.plugins.httpretty.HEAD",
    "موكيت_بلوجينس_هتبريتي_PATCH": "mocket.plugins.httpretty.PATCH",
    "موكيت_بلوجينس_هتبريتي_POST": "mocket.plugins.httpretty.POST",
    "موكيت_بلوجينس_هتبريتي_PUT": "mocket.plugins.httpretty.PUT",
    "موكيت_بلوجينس_هتبريتي_احذف": "mocket.plugins.httpretty.DELETE",
    "موكيت_بلوجينس_هتبريتي_خيارات": "mocket.plugins.httpretty.OPTIONS",
    "موكيت_بلوجينس_هتبريتي_ينكودينج": "mocket.plugins.httpretty.ENCODING",
    "موكيت_كومبات_ينكودينج": "mocket.compat.ENCODING",
    "موكيت_موكس_موكريديس_OK": "mocket.mocks.mockredis.OK",
    "موكيت_موكس_موكريديس_كويويد": "mocket.mocks.mockredis.QUEUED",
    "موكيت_موكس_موكهتب_ASCII": "mocket.mocks.mockhttp.ASCII",
    "موكيت_موكس_موكهتب_CRLF": "mocket.mocks.mockhttp.CRLF",
    "موكيت_موكس_موكهتب_ينتري_GET": "mocket.mocks.mockhttp.Entry.GET",
    "موكيت_موكس_موكهتب_ينتري_HEAD": "mocket.mocks.mockhttp.Entry.HEAD",
    "موكيت_موكس_موكهتب_ينتري_PATCH": "mocket.mocks.mockhttp.Entry.PATCH",
    "موكيت_موكس_موكهتب_ينتري_POST": "mocket.mocks.mockhttp.Entry.POST",
    "موكيت_موكس_موكهتب_ينتري_PUT": "mocket.mocks.mockhttp.Entry.PUT",
    "موكيت_موكس_موكهتب_ينتري_TRACE": "mocket.mocks.mockhttp.Entry.TRACE",
    "موكيت_موكس_موكهتب_ينتري_احذف": "mocket.mocks.mockhttp.Entry.DELETE",
    "موكيت_موكس_موكهتب_ينتري_خيارات": "mocket.mocks.mockhttp.Entry.OPTIONS",
    "موكيت_موكس_موكهتب_ينتري_كونيكت": "mocket.mocks.mockhttp.Entry.CONNECT",
    "موكيت_موكس_موكهتب_ينكودينج": "mocket.mocks.mockhttp.ENCODING",
    "موكيت_موكيت_TYPE_تشيكينج": "mocket.mocket.TYPE_CHECKING",
    "موكيت_نمط_TYPE_تشيكينج": "mocket.mode.TYPE_CHECKING",
}

IMPORT_MODULES = ['mocket', 'mocket.compat', 'mocket.decorators.async_mocket', 'mocket.decorators.mocketizer', 'mocket.entry', 'mocket.exceptions', 'mocket.inject', 'mocket.io', 'mocket.mocket', 'mocket.mocks.mockhttp', 'mocket.mocks.mockredis', 'mocket.mode', 'mocket.plugins.aiohttp_connector', 'mocket.plugins.httpretty', 'mocket.plugins.pook_mock_engine', 'mocket.recording', 'mocket.socket', 'mocket.ssl.context', 'mocket.ssl.socket', 'mocket.urllib3', 'mocket.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mocket)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOCKET_HELP = [
    "# mocket - مكتبة mocket للغة APL",
]

_MOCKET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mocket_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOCKET_CONSTS:
        return MOCKET_CONSTS[word]
    if word in MOCKET_FUNCS:
        return MOCKET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOCKET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOCKET_TOKEN.sub(_mocket_replace, text)
