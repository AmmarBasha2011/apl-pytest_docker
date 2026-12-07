"""مولّد تلقائياً — مكتبة pytest_docker لـ APL.

مكتبة pytest_docker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_docker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DOCKER_FUNCS = {
    "بيتيست_دوكير_بلوجين_جلب_دوكير_سيرفيسيس": "pytest_docker.plugin.get_docker_services",
    "بيتيست_دوكير_بلوجين_جلب_دوكير_يب": "pytest_docker.plugin.get_docker_ip",
    "بيتيست_دوكير_بلوجين_جلب_سيتوب_كوماند": "pytest_docker.plugin.get_setup_command",
    "بيتيست_دوكير_بلوجين_جلب_كلينوب_كوماند": "pytest_docker.plugin.get_cleanup_command",
    "بيتيست_دوكير_بلوجين_دوكير_كومبوس_يكسيكوتور": "pytest_docker.plugin.DockerComposeExecutor",
    "بيتيست_دوكير_بلوجين_دوكير_كومبوس_يكسيكوتور_يكسيكوت": "pytest_docker.plugin.DockerComposeExecutor.execute",
    "بيتيست_دوكير_بلوجين_سيرفيسيس": "pytest_docker.plugin.Services",
    "بيتيست_دوكير_بلوجين_سيرفيسيس_انتظار_ونتيل_ريسبونسيف": "pytest_docker.plugin.Services.wait_until_responsive",
    "بيتيست_دوكير_بلوجين_سيرفيسيس_بورت_فور": "pytest_docker.plugin.Services.port_for",
    "بيتيست_دوكير_بلوجين_كونتينيرس_سكوب": "pytest_docker.plugin.containers_scope",
    "بيتيست_دوكير_بلوجين_نص_إلى_قائمة": "pytest_docker.plugin.str_to_list",
    "بيتيست_دوكير_بلوجين_يكسيكوت": "pytest_docker.plugin.execute",
    "بيتيست_دوكير_بيتيست_ادوبتيون": "pytest_docker.pytest_addoption",
}

PYTEST_DOCKER_CONSTS = {
}

IMPORT_MODULES = ['pytest_docker', 'pytest_docker.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_docker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DOCKER_HELP = [
    "# pytest_docker - مكتبة pytest_docker للغة APL",
]

_PYTEST_DOCKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_docker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DOCKER_CONSTS:
        return PYTEST_DOCKER_CONSTS[word]
    if word in PYTEST_DOCKER_FUNCS:
        return PYTEST_DOCKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DOCKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DOCKER_TOKEN.sub(_pytest_docker_replace, text)
