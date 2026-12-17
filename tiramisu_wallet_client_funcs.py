"""مولّد تلقائياً — مكتبة tiramisu_wallet_client لـ APL.

مكتبة tiramisu_wallet_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tiramisu_wallet_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIRAMISU_WALLET_CLIENT_FUNCS = {
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيت_إنشاء": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.asset_create",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيتس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.assets",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيتس_مينت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.assets_mint",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيتس_مينت_انتظار_فينيشيد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.assets_mint_wait_finished",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيتس_مينت_نفت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.assets_mint_nft",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_اسيتس_مينت_نفت_انتظار_فينيشيد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.assets_mint_nft_wait_finished",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بالانسيس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.balances",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بالانسيس_رجب": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.balances_rgb",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بالانسيس_نفت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.balances_nft",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بالانك_إنشاء": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.balance_create",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بوي_تابروت_اسيت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.buy_taproot_asset_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بوي_تابروت_اسيت_اسيت_انتظار_فينيشيد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.buy_taproot_asset_asset_wait_finished",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بوي_نفت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.buy_nft_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_بوي_نفت_اسيت_انتظار_فينيشيد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.buy_nft_asset_wait_finished",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيون": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transaction",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_انتظار_ستاتوس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_wait_status",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_ريسيف_بتك": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_receive_btc",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_ريسيف_بتك_جلب_ينفويك": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_receive_btc_get_invoice",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_ريسيف_بتك_لند": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_receive_btc_lnd",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_ريسيف_تابروت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_receive_taproot_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_ريسيف_تابروت_اسيت_جلب_ينفويك": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_receive_taproot_asset_get_invoice",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_بتك": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_btc",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_بتك_انتظار_سينت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_btc_wait_sent",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_بتك_لند": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_btc_lnd",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_بتك_لنس_انتظار_سينت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_btc_lns_wait_sent",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_تابروت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_taproot_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_ينتيرنال": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_internal",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ترانساكتيونس_سيند_ينتيرنال_انتظار_سينت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.transactions_send_internal_wait_sent",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_جلب_بتك_بالانك": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.get_btc_balance",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_جلب_توكين": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.get_token",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_جلب_معلومات": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.get_info",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_جلب_وسير_يد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.get_user_id",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ريجيستير_وسير": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.register_user",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ريس_ويث_نص": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.raise_with_text",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_سيل_تابروت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.sell_taproot_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_سيل_تابروت_اسيت_انتظار_فينيشيد": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.sell_taproot_asset_wait_finished",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_قائمة_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.list_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_قائمة_نفت_اسيت": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.list_nft_asset",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_كوليكتيون": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.collection",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_كوليكتيونس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.collections",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_ليستينجس_مي": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.listings_my",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_نفتس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.nfts",
    "تيراميسو_واليت_كلينت_تيراميسو_كلينت_تيراميسو_كلينت_نوتيفيكاتيونس": "tiramisu_wallet_client.tiramisu_client.TiramisuClient.notifications",
}

TIRAMISU_WALLET_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['tiramisu_wallet_client', 'tiramisu_wallet_client.tiramisu_client']
IMPORT_CHECK = r"(?<![\w.])(?:tiramisu_wallet_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIRAMISU_WALLET_CLIENT_HELP = [
    "# tiramisu_wallet_client - مكتبة tiramisu_wallet_client للغة APL",
]

_TIRAMISU_WALLET_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tiramisu_wallet_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIRAMISU_WALLET_CLIENT_CONSTS:
        return TIRAMISU_WALLET_CLIENT_CONSTS[word]
    if word in TIRAMISU_WALLET_CLIENT_FUNCS:
        return TIRAMISU_WALLET_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIRAMISU_WALLET_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIRAMISU_WALLET_CLIENT_TOKEN.sub(_tiramisu_wallet_client_replace, text)
