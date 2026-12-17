#!/usr/bin/env python3
import argparse
import re
from dataclasses import dataclass
from html import escape
from pathlib import Path

try:
    from .sync import CATEGORIES, ROOT, read_local, write_if_changed
except ImportError:
    from sync import CATEGORIES, ROOT, read_local, write_if_changed

PAGE_URL = "https://freebeat.ai/ai-image-generator?utm_source=github&utm_medium=awesome&utm_campaign=muse-image-2"
REPO = "https://github.com/freebeatfit/awesome-muse-image-2-prompts"
SISTER_REPO = "https://github.com/freebeatfit/awesome-muse-video-2-prompts"
README_LIMIT = 512_000

HERO_IDS = (
    "fal-meridian-magazine",
    "openrouter-spring-storefront-edit",
    "higgsfield-comic-page-swap",
    "meta-research-01-desert-delivery",
    "meta-research-02-uyuni",
    "meta-research-12-origami-herd",
    "meta-cookbook-ceramic-turn2",
    "meta-cookbook-brightwater-end-card",
    "meta-cookbook-pips-tea-hero",
)


@dataclass(frozen=True)
class Labels:
    language: str
    sister_line: str
    counts: str
    make: str
    intro: str
    comparison: str
    columns: tuple
    rows: tuple
    contents: str
    categories: tuple
    prompt: str
    full_prompt: str
    try_it: str
    original_badge: str
    t2i_badge: str
    edit_badge_one: str
    edit_badge_many: str
    skill: str
    skill_text: str
    add: str
    issue: str
    pull_request: str
    star: str
    credits: str
    credit_text: str
    more_prefix: str


LABELS = {
    "en": Labels(
        "English",
        "Looking for Meta Muse Video 2.0 prompts? See the sister repo: [Awesome Muse Video 2 Prompts]({sister}).",
        "{total} prompts ({published} published with previews · {originals} Freebeat originals), updated daily",
        "Try Freebeat AI Image Generator",
        "Meta released **Muse Image 2.0** on December 16, 2026 for text-to-image generation and plain-language editing with **1 to 10 reference images** (see [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "This collection pairs verified published Muse Image 2 prompts with Freebeat original starter prompts built for precise edits, multi-image composition, typography, and editorial portraits. "
        "Freebeat's AI image tool runs its best live image models today, and Muse Image 2 joins when it lands.",
        "README vs. Freebeat one-click tool",
        ("This README", "Freebeat one-click tool"),
        (
            ("Workflow", "Copy a prompt and paste it into your own client or API", "Open the browser studio and generate in one click"),
            ("Inputs", "Manage text prompts and reference uploads by hand", "Text-to-image and reference-based image editing in one workspace"),
            ("Sizing", "Set custom pixel dimensions or ratios in code", "Pick common aspect ratios without writing parameters"),
            ("Video & music", "Still images only", "Turn finished stills into video with sound or a beat-synced music video"),
            ("Live models", "Muse Image 2.0 prompt reference library", "Runs Freebeat's best live image models now; Muse Image 2 joins when it lands"),
        ),
        "Contents",
        (
            "Precise Edits",
            "Multi-Image Composition",
            "Typography & Layouts",
            "Editorial & Portraits",
            "Cinematic Scenes",
            "Landscapes & Interiors",
            "More",
        ),
        "Prompt",
        "Read the full prompt",
        "Try it on Freebeat",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "Install as a skill",
        "Use these Muse Image 2 prompts in Claude Code or Codex.",
        "Add a prompt",
        "Submit an issue",
        "Open a pull request",
        "Star this repo to find it again.",
        "Credits",
        "Published prompts and preview images belong to the creators and launch pages linked on each entry. Freebeat original starter prompts are MIT-licensed.",
        "Sister repo: ",
    ),
    "zh-CN": Labels(
        "简体中文",
        "在找 Meta Muse Video 2.0 提示词？请查看姊妹仓库：[Awesome Muse Video 2 Prompts]({sister})。",
        "共收录 {total} 条提示词（{published} 条公开发布含预览图 · {originals} 条 Freebeat 原创），每日更新",
        "打开 Freebeat AI 图像生成器",
        "Meta 于 2026 年 12 月 16 日发布 **Muse Image 2.0**，支持文生图以及最多 **1 到 10 张参考图**的自然语言改图与多图合成（参数见 [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)）。"
        "本仓库汇总公开发布的 Muse Image 2 真实提示词与预览图，并附带面向精准局部修改、多图合成、排版文字与杂志人像的 Freebeat 原创起步提示词。"
        "Freebeat 图像工具目前已上线多款主力图像模型，Muse Image 2 上线后也将第一时间接入。",
        "README 手动复制 vs. Freebeat 一键工具",
        ("本 README", "Freebeat 一键工具"),
        (
            ("使用方式", "复制提示词，自行粘贴到客户端或 API", "浏览器直接打开，一键出图"),
            ("输入支持", "手动准备提示词与参考图上传", "同一工作台内完成文生图与参考图编辑"),
            ("画面尺寸", "需在请求中自行指定宽高或比例", "常用比例一键切换，无需手写参数"),
            ("视频与音乐", "仅限静态图片", "可将成图继续生成有声视频或踩点音乐视频"),
            ("当前模型", "Muse Image 2.0 提示词参考库", "现已运行 Freebeat 主力图像模型，Muse Image 2 到位即接入"),
        ),
        "目录",
        (
            "精准局部编辑",
            "多图合成（最多 10 图）",
            "字体排版与版式",
            "杂志感与人像",
            "电影感场景",
            "风景与室内空间",
            "更多",
        ),
        "提示词",
        "阅读完整提示词",
        "在 Freebeat 试做",
        "Freebeat original",
        "文生图",
        "编辑 · 1 张参考图",
        "编辑 · {n} 张参考图",
        "安装为技能",
        "在 Claude Code 或 Codex 中直接调用这些 Muse Image 2 提示词。",
        "提交提示词",
        "提交 Issue",
        "发起 Pull Request",
        "给仓库点个 Star，下次直接找到。",
        "鸣谢",
        "公开发布的提示词与预览图归各条目链接的原发布方与创作者所有；Freebeat 原创起步提示词采用 MIT 许可。",
        "姊妹仓库：",
    ),
    "ja": Labels(
        "日本語",
        "Meta Muse Video 2.0 のプロンプトをお探しですか？姉妹リポジトリ：[Awesome Muse Video 2 Prompts]({sister})",
        "全 {total} 件のプロンプト（公開事例 {published} 件・プレビュー付き ／ Freebeat オリジナル {originals} 件）、毎日更新",
        "Freebeat AI 画像ジェネレーターを開く",
        "Meta は 2026 年 12 月 16 日に **Muse Image 2.0** を公開しました。テキストからの画像生成に加え、**1〜10 枚の参照画像**を使った自然言語による編集・合成に対応します（仕様は [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)）。"
        "本リポジトリでは、公開済みの Muse Image 2 実例プロンプトと、精密編集・複数画像合成・タイポグラフィ・エディトリアル人物写真向けの Freebeat オリジナルプロンプトを収録しています。"
        "Freebeat の画像ツールでは現在トップクラスの公開画像モデルを利用でき、Muse Image 2 も対応次第追加されます。",
        "README と Freebeat ワンクリックツールの比較",
        ("この README", "Freebeat ワンクリックツール"),
        (
            ("作業フロー", "プロンプトをコピーして別ツールや API に貼り付け", "ブラウザで開いてワンクリック生成"),
            ("入力", "テキストと参照画像の管理を手動で行う", "テキスト生成と参照画像編集を一つの画面で完結"),
            ("サイズ設定", "コードで解像度や比率を指定", "パラメータ入力なしで主要アスペクト比を選択"),
            ("動画・音楽", "静止画のみ", "作成した画像を音声付き動画やビート同期 MV へ展開"),
            ("利用可能モデル", "Muse Image 2.0 プロンプト集", "現在は Freebeat の主要ライブ画像モデルを実行、Muse Image 2 は対応次第追加"),
        ),
        "目次",
        (
            "精密な画像編集",
            "複数画像の合成",
            "タイポグラフィ・レイアウト",
            "エディトリアル・ポートレート",
            "シネマティックシーン",
            "風景・インテリア",
            "その他",
        ),
        "プロンプト",
        "プロンプト全文を見る",
        "Freebeat で試す",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "スキルとしてインストール",
        "Claude Code や Codex でこれらの Muse Image 2 プロンプトを活用できます。",
        "プロンプトを追加",
        "Issue を作成",
        "プルリクエストを作成",
        "また見つけられるように、このリポジトリにスターを付けてください。",
        "クレジット",
        "公開プロンプトおよびプレビュー画像の権利は各リンク先の作成者・公開元に帰属します。Freebeat オリジナルプロンプトは MIT ライセンスです。",
        "姉妹リポジトリ: ",
    ),
    "ko": Labels(
        "한국어",
        "Meta Muse Video 2.0 프롬프트를 찾으시나요? 자매 저장소: [Awesome Muse Video 2 Prompts]({sister})",
        "총 {total}개 프롬프트(공개 사례 {published}개·미리보기 포함 · Freebeat 오리지널 {originals}개), 매일 업데이트",
        "Freebeat AI 이미지 생성기 열기",
        "Meta는 2026년 12월 16일 텍스트 투 이미지와 **참조 이미지 1~10장** 기반 자연어 편집을 지원하는 **Muse Image 2.0**을 공개했습니다(세부 사양: [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "이 저장소는 검증된 Muse Image 2 공개 프롬프트와 정밀 편집·다중 이미지 합성·타이포그래피·에디토리얼 인물용 Freebeat 오리지널 스타터 프롬프트를 함께 제공합니다. "
        "Freebeat 이미지 도구는 현재 최신 라이브 이미지 모델을 실행하며, Muse Image 2는 지원 시점에 합류합니다.",
        "README vs. Freebeat 원클릭 도구",
        ("이 README", "Freebeat 원클릭 도구"),
        (
            ("작업 방식", "프롬프트를 복사해 별도 클라이언트나 API에 붙여넣기", "브라우저에서 바로 열고 원클릭 생성"),
            ("입력", "프롬프트와 참조 이미지 업로드를 직접 관리", "한 작업 공간에서 텍스트 생성과 참조 이미지 편집 지원"),
            ("크기·비율", "코드로 픽셀 크기나 비율을 직접 지정", "파라미터 입력 없이 자주 쓰는 비율을 바로 선택"),
            ("영상·음악", "정지 이미지만 지원", "완성 이미지를 사운드 영상이나 비트 동기화 뮤직비디오로 확장"),
            ("지원 모델", "Muse Image 2.0 프롬프트 아카이브", "현재 Freebeat의 주력 라이브 이미지 모델 실행, Muse Image 2는 출시 연동 시 합류"),
        ),
        "목차",
        (
            "정밀 편집",
            "다중 이미지 합성",
            "타이포그래피 및 레이아웃",
            "에디토리얼 및 인물",
            "시네마틱 장면",
            "풍경 및 인테리어",
            "기타",
        ),
        "프롬프트",
        "전체 프롬프트 보기",
        "Freebeat에서 사용해 보기",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "스킬 설치",
        "Claude Code나 Codex에서 이 Muse Image 2 프롬프트를 바로 사용하세요.",
        "프롬프트 추가",
        "이슈 등록",
        "풀 리퀘스트 열기",
        "다시 찾을 수 있도록 저장소에 별을 남겨 주세요.",
        "크레딧",
        "공개 프롬프트와 미리보기 이미지는 각 항목에 링크된 원작성자에게 귀속됩니다. Freebeat 오리지널 스타터 프롬프트는 MIT 라이선스입니다.",
        "자매 저장소: ",
    ),
    "pt": Labels(
        "Português",
        "Procurando prompts do Meta Muse Video 2.0? Veja o repositório irmão: [Awesome Muse Video 2 Prompts]({sister}).",
        "{total} prompts ({published} publicados com prévias · {originals} originais Freebeat), atualização diária",
        "Abrir o gerador de imagens do Freebeat",
        "A Meta lançou o **Muse Image 2.0** em 16 de dezembro de 2026 para criação de imagens a partir de texto e edição em linguagem natural com **1 a 10 imagens de referência** (veja [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "Esta coleção reúne prompts reais publicados do Muse Image 2 junto com prompts iniciais originais do Freebeat para edições precisas, composição com várias referências, tipografia e retratos editoriais. "
        "A ferramenta de imagem do Freebeat já roda hoje seus melhores modelos ativos de imagem, e o Muse Image 2 entra assim que estiver disponível.",
        "README vs. ferramenta em um clique do Freebeat",
        ("Este README", "Ferramenta em um clique do Freebeat"),
        (
            ("Fluxo", "Copie um prompt e cole no seu cliente ou API", "Abra no navegador e gere em um clique"),
            ("Entradas", "Organize prompts e uploads de referência manualmente", "Texto para imagem e edição com referências no mesmo espaço"),
            ("Formato", "Defina dimensões em pixels ou proporções no código", "Escolha proporções comuns sem digitar parâmetros"),
            ("Vídeo e música", "Apenas imagens estáticas", "Transforme a imagem em vídeo com som ou videoclipe sincronizado à batida"),
            ("Modelos ativos", "Biblioteca de referência para Muse Image 2.0", "Roda hoje os melhores modelos de imagem do Freebeat; Muse Image 2 entra quando chegar"),
        ),
        "Índice",
        (
            "Edições precisas",
            "Composição com múltiplas imagens",
            "Tipografia e layouts",
            "Editorial e retratos",
            "Cenas cinematográficas",
            "Paisagens e interiores",
            "Mais",
        ),
        "Prompt",
        "Leia o prompt completo",
        "Experimente no Freebeat",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "Instale como skill",
        "Use estes prompts do Muse Image 2 no Claude Code ou no Codex.",
        "Adicione um prompt",
        "Abra uma issue",
        "Abra um pull request",
        "Dê uma estrela ao repositório para encontrá-lo depois.",
        "Créditos",
        "Os prompts publicados e prévias pertencem aos criadores e páginas de lançamento citados em cada item. Os prompts originais do Freebeat usam licença MIT.",
        "Repositório irmão: ",
    ),
    "es": Labels(
        "Español",
        "¿Buscas prompts de Meta Muse Video 2.0? Mira el repositorio hermano: [Awesome Muse Video 2 Prompts]({sister}).",
        "{total} prompts ({published} publicados con vista previa · {originals} originales de Freebeat), actualización diaria",
        "Probar el generador de imágenes de Freebeat",
        "Meta lanzó **Muse Image 2.0** el 16 de diciembre de 2026 para generación texto a imagen y edición en lenguaje natural con **1 a 10 imágenes de referencia** (consulta [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "Esta colección combina prompts publicados y verificados de Muse Image 2 con prompts iniciales originales de Freebeat para ediciones precisas, composición multi-imagen, tipografía y retratos editoriales. "
        "La herramienta de imagen de Freebeat ejecuta hoy sus mejores modelos activos de imagen, y Muse Image 2 se sumará en cuanto esté disponible.",
        "README vs. herramienta en un clic de Freebeat",
        ("Este README", "Herramienta en un clic de Freebeat"),
        (
            ("Flujo", "Copia el prompt y pégalo en tu cliente o API", "Abre el estudio en el navegador y genera en un clic"),
            ("Entradas", "Gestiona texto y subida de referencias a mano", "Texto a imagen y edición con referencias en el mismo espacio"),
            ("Tamaño", "Configura píxeles o proporciones en código", "Elige relaciones de aspecto habituales sin escribir parámetros"),
            ("Vídeo y música", "Solo imagen fija", "Convierte el resultado en vídeo con sonido o videoclip sincronizado al ritmo"),
            ("Modelos activos", "Biblioteca de prompts para Muse Image 2.0", "Ejecuta hoy los mejores modelos de imagen de Freebeat; Muse Image 2 se unirá cuando llegue"),
        ),
        "Índice",
        (
            "Ediciones precisas",
            "Composición multi-imagen",
            "Tipografía y maquetación",
            "Editorial y retratos",
            "Escenas cinematográficas",
            "Paisajes e interiores",
            "Más",
        ),
        "Prompt",
        "Lee el prompt completo",
        "Pruébalo en Freebeat",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "Instala la skill",
        "Usa estos prompts de Muse Image 2 en Claude Code o Codex.",
        "Añade un prompt",
        "Abre una issue",
        "Abre un pull request",
        "Dale una estrella al repositorio para volver a encontrarlo.",
        "Créditos",
        "Los prompts publicados y vistas previas pertenecen a los creadores y fuentes enlazados en cada entrada. Los prompts originales de Freebeat tienen licencia MIT.",
        "Repositorio hermano: ",
    ),
    "fr": Labels(
        "Français",
        "Vous cherchez des prompts Meta Muse Video 2.0 ? Voir le dépôt frère : [Awesome Muse Video 2 Prompts]({sister}).",
        "{total} prompts ({published} publiés avec aperçu · {originals} originaux Freebeat), mis à jour chaque jour",
        "Essayer le générateur d’images Freebeat",
        "Meta a lancé **Muse Image 2.0** le 16 décembre 2026 pour la génération texte-image et l’édition en langage naturel avec **1 à 10 images de référence** (voir [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "Cette collection réunit des prompts Muse Image 2 publiés et vérifiés ainsi que des prompts de départ originaux Freebeat conçus pour l’édition précise, la composition multi-références, la typographie et le portrait éditorial. "
        "L’outil image de Freebeat fait déjà tourner ses meilleurs modèles d’image en production aujourd’hui, et Muse Image 2 les rejoindra dès son arrivée.",
        "README vs outil en un clic Freebeat",
        ("Ce README", "Outil en un clic Freebeat"),
        (
            ("Flux", "Copiez le prompt et collez-le dans votre client ou API", "Ouvrez le studio navigateur et générez en un clic"),
            ("Entrées", "Gérez prompts et envois de références manuellement", "Texte-image et édition avec références dans le même espace"),
            ("Format", "Définissez pixels ou ratios dans le code", "Choisissez les formats courants sans écrire de paramètres"),
            ("Vidéo et musique", "Image fixe uniquement", "Transformez l’image en vidéo sonorisée ou en clip calé sur le rythme"),
            ("Modèles actifs", "Bibliothèque de référence Muse Image 2.0", "Exécute dès maintenant les meilleurs modèles image de Freebeat ; Muse Image 2 arrivera dès disponibilité"),
        ),
        "Sommaire",
        (
            "Éditions précises",
            "Composition multi-images",
            "Typographie et mises en page",
            "Éditorial et portraits",
            "Scènes cinématographiques",
            "Paysages et intérieurs",
            "Autres",
        ),
        "Prompt",
        "Lire le prompt complet",
        "Essayer sur Freebeat",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "Installer comme skill",
        "Utilisez ces prompts Muse Image 2 dans Claude Code ou Codex.",
        "Ajouter un prompt",
        "Ouvrir une issue",
        "Ouvrir une pull request",
        "Ajoutez une étoile au dépôt pour le retrouver.",
        "Crédits",
        "Les prompts publiés et aperçus appartiennent aux créateurs et sources cités sur chaque entrée. Les prompts originaux Freebeat sont sous licence MIT.",
        "Dépôt frère : ",
    ),
    "de": Labels(
        "Deutsch",
        "Suchst du Prompts für Meta Muse Video 2.0? Siehe das Schwester-Repository: [Awesome Muse Video 2 Prompts]({sister}).",
        "{total} Prompts ({published} veröffentlicht mit Vorschau · {originals} Freebeat-Originale), täglich aktualisiert",
        "Freebeat AI-Bildgenerator öffnen",
        "Meta hat **Muse Image 2.0** am 16. Dezember 2026 für Text-zu-Bild und natürliche Bildbearbeitung mit **1 bis 10 Referenzbildern** veröffentlicht (Details in [MUSE-IMAGE-2-FACTS.md](MUSE-IMAGE-2-FACTS.md)). "
        "Diese Sammlung verbindet verifizierte veröffentlichte Muse-Image-2-Prompts mit Freebeat-Original-Starter-Prompts für präzise Edits, Multi-Image-Komposition, Typografie und Editorial-Porträts. "
        "Das Bild-Tool von Freebeat läuft heute mit seinen besten Live-Bildmodellen; Muse Image 2 kommt hinzu, sobald es verfügbar ist.",
        "README vs. Freebeat Ein-Klick-Tool",
        ("Dieses README", "Freebeat Ein-Klick-Tool"),
        (
            ("Ablauf", "Prompt kopieren und in eigenen Client oder API einfügen", "Im Browser öffnen und mit einem Klick generieren"),
            ("Eingaben", "Prompts und Referenz-Uploads manuell verwalten", "Text-zu-Bild und Referenz-Bearbeitung an einem Ort"),
            ("Format", "Pixelmaße oder Seitenverhältnisse im Code angeben", "Gängige Formate ohne Parameter-Tippen wählen"),
            ("Video & Musik", "Nur Standbilder", "Bilder in Videos mit Ton oder taktsynchrone Musikvideos verwandeln"),
            ("Live-Modelle", "Muse-Image-2.0-Prompt-Referenz", "Nutzt jetzt die besten Live-Bildmodelle von Freebeat; Muse Image 2 folgt zum Start"),
        ),
        "Inhalt",
        (
            "Präzise Bildbearbeitung",
            "Multi-Image-Komposition",
            "Typografie & Layouts",
            "Editorial & Porträts",
            "Kinematische Szenen",
            "Landschaften & Interieur",
            "Mehr",
        ),
        "Prompt",
        "Ganzen Prompt lesen",
        "In Freebeat ausprobieren",
        "Freebeat original",
        "text-to-image",
        "edit · 1 ref",
        "edit · {n} refs",
        "Als Skill installieren",
        "Nutze diese Muse-Image-2-Prompts in Claude Code oder Codex.",
        "Prompt hinzufügen",
        "Issue erstellen",
        "Pull Request öffnen",
        "Gib dem Repository einen Stern, damit du es wiederfindest.",
        "Danksagung",
        "Veröffentlichte Prompts und Vorschaubilder gehören den verlinkten Kreativen und Quellen. Freebeat-Original-Prompts stehen unter MIT-Lizenz.",
        "Schwester-Repo: ",
    ),
}


def freebeat_url():
    return PAGE_URL


def readme_path(language):
    return Path("README.md" if language == "en" else f"README.{language}.md")


def code_block(prompt):
    longest = max((len(run) for run in re.findall(r"`+", prompt)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}text\n{prompt}\n{fence}"


def image_link(entry, width, prefix=""):
    preview = entry.get("preview") or ""
    if not preview:
        return ""
    url = escape(freebeat_url(), quote=True)
    title = escape(entry["title"], quote=True)
    path = f"{prefix}{preview}"
    return f'<a href="{url}"><img src="{path}" width="{width}" alt="{title}" title="{title}"></a>'


def rank(entry):
    is_original = 1 if entry.get("source_type") == "original" else 0
    return is_original, -entry.get("likes", 0), entry["id"]


def mode_tag(entry, labels):
    mode = (entry.get("mode") or "text-to-image").strip().lower()
    refs = int(entry.get("ref_count") or 0)
    if mode == "edit":
        if refs <= 1:
            return f"`{labels.edit_badge_one}`"
        return f"`{labels.edit_badge_many.format(n=refs)}`"
    return f"`{labels.t2i_badge}`"


def hero(grouped):
    with_preview = {
        entry["id"]: entry
        for group in grouped.values()
        for entry in group
        if entry.get("preview")
    }
    picks = []
    picked = set()

    for entry_id in HERO_IDS:
        if entry_id in with_preview and entry_id not in picked:
            picks.append(with_preview[entry_id])
            picked.add(entry_id)

    for group in grouped.values():
        candidate = next((e for e in group if e.get("preview") and e["id"] not in picked), None)
        if candidate:
            picks.append(candidate)
            picked.add(candidate["id"])

    extras = sorted(
        (entry for entry in with_preview.values() if entry["id"] not in picked),
        key=rank,
    )
    return (picks + extras)[:9]


def render_entry(entry, labels, compact, prefix=""):
    entry_id = entry["id"]
    text = entry["prompt"]
    is_original = entry.get("source_type") == "original"
    meta = []
    if is_original:
        meta.append(f"**{labels.original_badge}**")
    else:
        meta.append(f"[@{entry['creator']}]({entry['post_url']})")
    meta.append(mode_tag(entry, labels))
    meta.append(f"**[{labels.try_it} →]({freebeat_url()})**")

    lines = [
        f'<a id="{entry_id}"></a>',
        f"### {escape(entry['title'])}",
        "",
    ]
    img = image_link(entry, 260, prefix)
    if img:
        lines += [img, ""]
    lines += [
        " · ".join(meta),
        "",
        "<details>",
        f"<summary>{labels.prompt}</summary>",
        "",
        code_block("\n".join(text.splitlines()[:3])[:250] + "…" if compact else text),
        "",
    ]
    if compact:
        lines += [f"[{labels.full_prompt}](prompts/{entry['category']}.md#{entry_id})", ""]
    lines += ["</details>", ""]
    return "\n".join(lines)


def render_readme(language, grouped, compact):
    labels = LABELS[language]
    entries = [entry for group in grouped.values() for entry in group]
    published_count = sum(1 for e in entries if e.get("source_type") != "original")
    original_count = len(entries) - published_count
    names = dict(zip(CATEGORIES, labels.categories, strict=True))
    language_row = " | ".join(
        f"**{other.language}**" if code == language else f"[{other.language}]({readme_path(code)})"
        for code, other in LABELS.items()
    )
    counts = labels.counts.format(total=len(entries), published=published_count, originals=original_count)
    sister_line = labels.sister_line.format(sister=SISTER_REPO)
    lines = [
        language_row,
        "",
        "# Awesome Muse Image 2 Prompts",
        "",
        sister_line,
        "",
    ]
    images = hero(grouped)
    for start in range(0, len(images), 3):
        cells = " ".join(image_link(entry, 240) for entry in images[start:start + 3])
        lines.append(f'<p align="center">{cells}</p>')
    lines += [
        "",
        f"**{counts}**",
        "",
        f"**[▶ {labels.make} →]({freebeat_url()})**",
        "",
        labels.intro,
        "",
        f"## {labels.comparison}",
        "",
        f"|  | {labels.columns[0]} | {labels.columns[1]} |",
        "| --- | --- | --- |",
    ]
    lines.extend(f"| **{aspect}** | {copy} | {click} |" for aspect, copy, click in labels.rows)
    lines += ["", f"## {labels.contents}", ""]
    lines.extend(f"- [{names[key]}](#{key}) ({len(group)})" for key, group in grouped.items() if group)
    lines += [f"- [{labels.skill}](#install-as-a-skill)", f"- [{labels.add}](#add-a-prompt)", ""]
    for key, group in grouped.items():
        if group:
            lines += [f'<a id="{key}"></a>', f"## {names[key]}", ""]
            lines.extend(render_entry(entry, labels, compact) for entry in group)
    lines += [
        '<a id="install-as-a-skill"></a>',
        f"## {labels.skill}",
        "",
        f"{labels.skill_text} [SKILL.md](SKILL.md)",
        "",
        '<a id="add-a-prompt"></a>',
        f"## {labels.add}",
        "",
        f"[{labels.issue}]({REPO}/issues/new?template=add-a-prompt.yml) · "
        f"[{labels.pull_request}]({REPO}/compare)",
        "",
        f"★ **{labels.star}**",
        "",
        f"## {labels.credits}",
        "",
        labels.credit_text,
        "",
        f"{labels.more_prefix}[Awesome Muse Video 2 Prompts]({SISTER_REPO})",
        "",
        "[MIT](LICENSE)",
        "",
    ]
    return "\n".join(lines)


def render_all(entries):
    grouped = {category: [] for category in CATEGORIES}
    for entry in sorted(entries, key=rank):
        grouped[entry["category"]].append(entry)
    pages = {readme_path(lang): render_readme(lang, grouped, compact=False) for lang in LABELS}
    if all(len(page.encode("utf-8")) < README_LIMIT for page in pages.values()):
        return pages
    pages = {readme_path(lang): render_readme(lang, grouped, compact=True) for lang in LABELS}
    if any(len(page.encode("utf-8")) >= README_LIMIT for page in pages.values()):
        raise ValueError("README exceeds the 512 KB limit even with prompt excerpts")
    for category, title in zip(CATEGORIES, LABELS["en"].categories, strict=True):
        if grouped[category]:
            rendered = "\n".join(render_entry(entry, LABELS["en"], False, "../") for entry in grouped[category])
            pages[Path("prompts") / f"{category}.md"] = f"# {title}\n\n[Back to the gallery](../README.md#{category})\n\n{rendered}"
    return pages


def main():
    parser = argparse.ArgumentParser(description="Generate the localized Muse Image 2 prompt galleries.")
    parser.add_argument("--check", action="store_true", help="Fail if generated Markdown is stale.")
    args = parser.parse_args()
    entries = read_local(ROOT / "data/prompts.json", None)
    if entries is None:
        parser.error("data/prompts.json is missing; run scripts/sync.py first")
    stale = []
    for name, page in render_all(entries).items():
        path = ROOT / name
        expected = page.encode("utf-8")
        if args.check:
            if not path.exists() or path.read_bytes() != expected:
                stale.append(str(name))
        else:
            write_if_changed(path, expected)
    if stale:
        print("Stale files: " + ", ".join(stale))
        return 1
    print("README and category pages are current." if args.check else "Generated README and category pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
