"""مولّد تلقائياً — مكتبة seaborn لـ APL.

رسوم إحصائية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية seaborn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEABORN_FUNCS = {
    "سيبورن_اكسيسجريد_بيربلوت": "seaborn.axisgrid.pairplot",
    "سيبورن_اكسيسجريد_جريد": "seaborn.axisgrid.Grid",
    "سيبورن_اكسيسجريد_جريد_أضف_ليجيند": "seaborn.axisgrid.Grid.add_legend",
    "سيبورن_اكسيسجريد_جريد_تيغت_لياوت": "seaborn.axisgrid.Grid.tight_layout",
    "سيبورن_اكسيسجريد_جريد_تيك_بارامس": "seaborn.axisgrid.Grid.tick_params",
    "سيبورن_اكسيسجريد_جوينت_جريد": "seaborn.axisgrid.JointGrid",
    "سيبورن_اكسيسجريد_جوينت_جريد_بلوت": "seaborn.axisgrid.JointGrid.plot",
    "سيبورن_اكسيسجريد_جوينت_جريد_بلوت_جوينت": "seaborn.axisgrid.JointGrid.plot_joint",
    "سيبورن_اكسيسجريد_جوينت_جريد_بلوت_مارجينالس": "seaborn.axisgrid.JointGrid.plot_marginals",
    "سيبورن_اكسيسجريد_جوينت_جريد_ريفلين": "seaborn.axisgrid.JointGrid.refline",
    "سيبورن_اكسيسجريد_جوينت_جريد_ضبط_اكسيس_لابيلس": "seaborn.axisgrid.JointGrid.set_axis_labels",
    "سيبورن_اكسيسجريد_جوينتبلوت": "seaborn.axisgrid.jointplot",
    "سيبورن_اكسيسجريد_زوج_جريد": "seaborn.axisgrid.PairGrid",
    "سيبورن_اكسيسجريد_زوج_جريد_طبّق": "seaborn.axisgrid.PairGrid.map",
    "سيبورن_اكسيسجريد_زوج_جريد_طبّق_دياج": "seaborn.axisgrid.PairGrid.map_diag",
    "سيبورن_اكسيسجريد_زوج_جريد_طبّق_لوير": "seaborn.axisgrid.PairGrid.map_lower",
    "سيبورن_اكسيسجريد_زوج_جريد_طبّق_وبير": "seaborn.axisgrid.PairGrid.map_upper",
    "سيبورن_اكسيسجريد_زوج_جريد_طبّق_وفدياج": "seaborn.axisgrid.PairGrid.map_offdiag",
    "سيبورن_اكسيسجريد_فاسيت_جريد": "seaborn.axisgrid.FacetGrid",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ديسبين": "seaborn.axisgrid.FacetGrid.despine",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ريفلين": "seaborn.axisgrid.FacetGrid.refline",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_اكسيس_لابيلس": "seaborn.axisgrid.FacetGrid.set_axis_labels",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_تيتليس": "seaborn.axisgrid.FacetGrid.set_titles",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_كستيكلابيلس": "seaborn.axisgrid.FacetGrid.set_xticklabels",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_كسلابيلس": "seaborn.axisgrid.FacetGrid.set_xlabels",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_يتيكلابيلس": "seaborn.axisgrid.FacetGrid.set_yticklabels",
    "سيبورن_اكسيسجريد_فاسيت_جريد_ضبط_يلابيلس": "seaborn.axisgrid.FacetGrid.set_ylabels",
    "سيبورن_اكسيسجريد_فاسيت_جريد_طبّق": "seaborn.axisgrid.FacetGrid.map",
    "سيبورن_اكسيسجريد_فاسيت_جريد_طبّق_داتافرام": "seaborn.axisgrid.FacetGrid.map_dataframe",
    "سيبورن_اكسيسجريد_فاسيت_جريد_فاسيت_اكسيس": "seaborn.axisgrid.FacetGrid.facet_axis",
    "سيبورن_اكسيسجريد_فاسيت_جريد_فاسيت_بيانات": "seaborn.axisgrid.FacetGrid.facet_data",
    "سيبورن_الجوريثمس_بوتستراب": "seaborn.algorithms.bootstrap",
    "سيبورن_باليتيس_بليند_باليت": "seaborn.palettes.blend_palette",
    "سيبورن_باليتيس_دارك_باليت": "seaborn.palettes.dark_palette",
    "سيبورن_باليتيس_ديفيرجينج_باليت": "seaborn.palettes.diverging_palette",
    "سيبورن_باليتيس_ضبط_كولور_كوديس": "seaborn.palettes.set_color_codes",
    "سيبورن_باليتيس_كريون_باليت": "seaborn.palettes.crayon_palette",
    "سيبورن_باليتيس_كسكد_باليت": "seaborn.palettes.xkcd_palette",
    "سيبورن_باليتيس_كوبيهيليكس_باليت": "seaborn.palettes.cubehelix_palette",
    "سيبورن_باليتيس_كولور_باليت": "seaborn.palettes.color_palette",
    "سيبورن_باليتيس_ليغت_باليت": "seaborn.palettes.light_palette",
    "سيبورن_باليتيس_مبل_باليت": "seaborn.palettes.mpl_palette",
    "سيبورن_باليتيس_هلس_باليت": "seaborn.palettes.hls_palette",
    "سيبورن_باليتيس_هوسل_باليت": "seaborn.palettes.husl_palette",
    "سيبورن_ديستريبوتيونس_ديسبلوت": "seaborn.distributions.displot",
    "سيبورن_ديستريبوتيونس_ديستبلوت": "seaborn.distributions.distplot",
    "سيبورن_ديستريبوتيونس_روجبلوت": "seaborn.distributions.rugplot",
    "سيبورن_ديستريبوتيونس_كديبلوت": "seaborn.distributions.kdeplot",
    "سيبورن_ديستريبوتيونس_هيستبلوت": "seaborn.distributions.histplot",
    "سيبورن_ديستريبوتيونس_يكدفبلوت": "seaborn.distributions.ecdfplot",
    "سيبورن_ركمود_اكسيس_ستيل": "seaborn.rcmod.axes_style",
    "سيبورن_ركمود_بلوتينج_كونتيكست": "seaborn.rcmod.plotting_context",
    "سيبورن_ركمود_ريسيت_ديفاولتس": "seaborn.rcmod.reset_defaults",
    "سيبورن_ركمود_ريسيت_وريج": "seaborn.rcmod.reset_orig",
    "سيبورن_ركمود_ضبط": "seaborn.rcmod.set",
    "سيبورن_ركمود_ضبط_باليت": "seaborn.rcmod.set_palette",
    "سيبورن_ركمود_ضبط_ثيم": "seaborn.rcmod.set_theme",
    "سيبورن_ركمود_ضبط_ستيل": "seaborn.rcmod.set_style",
    "سيبورن_ركمود_ضبط_كونتيكست": "seaborn.rcmod.set_context",
    "سيبورن_ريجريسيون_ريجبلوت": "seaborn.regression.regplot",
    "سيبورن_ريجريسيون_ريسيدبلوت": "seaborn.regression.residplot",
    "سيبورن_ريجريسيون_لمبلوت": "seaborn.regression.lmplot",
    "سيبورن_ريلاتيونال_ريلبلوت": "seaborn.relational.relplot",
    "سيبورن_ريلاتيونال_سكاتيربلوت": "seaborn.relational.scatterplot",
    "سيبورن_ريلاتيونال_لينيبلوت": "seaborn.relational.lineplot",
    "سيبورن_كاتيجوريكال_باربلوت": "seaborn.categorical.barplot",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_ارتيستس": "seaborn.categorical.BoxPlotArtists",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_كونتينير": "seaborn.categorical.BoxPlotContainer",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_كونتينير_احذف": "seaborn.categorical.BoxPlotContainer.remove",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_كونتينير_جلب_تشيلدرين": "seaborn.categorical.BoxPlotContainer.get_children",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_كونتينير_جلب_لابيل": "seaborn.categorical.BoxPlotContainer.get_label",
    "سيبورن_كاتيجوريكال_بوكس_بلوت_كونتينير_ضبط_لابيل": "seaborn.categorical.BoxPlotContainer.set_label",
    "سيبورن_كاتيجوريكال_بوكسبلوت": "seaborn.categorical.boxplot",
    "سيبورن_كاتيجوريكال_بوكسينبلوت": "seaborn.categorical.boxenplot",
    "سيبورن_كاتيجوريكال_بوينتبلوت": "seaborn.categorical.pointplot",
    "سيبورن_كاتيجوريكال_بيسوارم": "seaborn.categorical.Beeswarm",
    "سيبورن_كاتيجوريكال_بيسوارم_أضف_جوتيرس": "seaborn.categorical.Beeswarm.add_gutters",
    "سيبورن_كاتيجوريكال_بيسوارم_أول_نون_وفيرلابينج_كانديدات": "seaborn.categorical.Beeswarm.first_non_overlapping_candidate",
    "سيبورن_كاتيجوريكال_بيسوارم_بوسيتيون_كانديداتيس": "seaborn.categorical.Beeswarm.position_candidates",
    "سيبورن_كاتيجوريكال_بيسوارم_بيسوارم": "seaborn.categorical.Beeswarm.beeswarm",
    "سيبورن_كاتيجوريكال_بيسوارم_كاولد_وفيرلاب": "seaborn.categorical.Beeswarm.could_overlap",
    "سيبورن_كاتيجوريكال_ستريبلوت": "seaborn.categorical.stripplot",
    "سيبورن_كاتيجوريكال_سوارمبلوت": "seaborn.categorical.swarmplot",
    "سيبورن_كاتيجوريكال_فيولينبلوت": "seaborn.categorical.violinplot",
    "سيبورن_كاتيجوريكال_كاتبلوت": "seaborn.categorical.catplot",
    "سيبورن_كاتيجوريكال_كاونتبلوت": "seaborn.categorical.countplot",
    "سيبورن_ماتريكس_ديندروجرام": "seaborn.matrix.dendrogram",
    "سيبورن_ماتريكس_كلوستير_جريد": "seaborn.matrix.ClusterGrid",
    "سيبورن_ماتريكس_كلوستير_جريد_بلوت": "seaborn.matrix.ClusterGrid.plot",
    "سيبورن_ماتريكس_كلوستير_جريد_بلوت_ديندروجرامس": "seaborn.matrix.ClusterGrid.plot_dendrograms",
    "سيبورن_ماتريكس_كلوستير_جريد_بلوت_كولورس": "seaborn.matrix.ClusterGrid.plot_colors",
    "سيبورن_ماتريكس_كلوستير_جريد_بلوت_ماتريكس": "seaborn.matrix.ClusterGrid.plot_matrix",
    "سيبورن_ماتريكس_كلوستير_جريد_ديم_راتيوس": "seaborn.matrix.ClusterGrid.dim_ratios",
    "سيبورن_ماتريكس_كلوستير_جريد_ز_سكور": "seaborn.matrix.ClusterGrid.z_score",
    "سيبورن_ماتريكس_كلوستير_جريد_ستاندارد_سكال": "seaborn.matrix.ClusterGrid.standard_scale",
    "سيبورن_ماتريكس_كلوستير_جريد_فورمات_بيانات": "seaborn.matrix.ClusterGrid.format_data",
    "سيبورن_ماتريكس_كلوستير_جريد_كولور_قائمة_إلى_ماتريكس_اند_كماب": "seaborn.matrix.ClusterGrid.color_list_to_matrix_and_cmap",
    "سيبورن_ماتريكس_كلوستيرماب": "seaborn.matrix.clustermap",
    "سيبورن_ماتريكس_هيتماب": "seaborn.matrix.heatmap",
    "سيبورن_ميسكبلوت_بالبلوت": "seaborn.miscplot.palplot",
    "سيبورن_ميسكبلوت_دوجبلوت": "seaborn.miscplot.dogplot",
    "سيبورن_وتيلس_إلى_وتف_8": "seaborn.utils.to_utf8",
    "سيبورن_وتيلس_احذف_نا": "seaborn.utils.remove_na",
    "سيبورن_وتيلس_ادجوست_ليجيند_سوبتيتليس": "seaborn.utils.adjust_legend_subtitles",
    "سيبورن_وتيلس_اكسلابيل": "seaborn.utils.axlabel",
    "سيبورن_وتيلس_اكسيس_تيكلابيلس_وفيرلاب": "seaborn.utils.axes_ticklabels_overlap",
    "سيبورن_وتيلس_اكسيس_تيكلابيلس_وفيرلاب_2": "seaborn.utils.axis_ticklabels_overlap",
    "سيبورن_وتيلس_جلب_بيانات_هوم": "seaborn.utils.get_data_home",
    "سيبورن_وتيلس_جلب_داتاسيت_ناميس": "seaborn.utils.get_dataset_names",
    "سيبورن_وتيلس_جلب_كولور_دورة": "seaborn.utils.get_color_cycle",
    "سيبورن_وتيلس_حمّل_داتاسيت": "seaborn.utils.load_dataset",
    "سيبورن_وتيلس_ديساتورات": "seaborn.utils.desaturate",
    "سيبورن_وتيلس_ديسبين": "seaborn.utils.despine",
    "سيبورن_وتيلس_ريلاتيف_لومينانك": "seaborn.utils.relative_luminance",
    "سيبورن_وتيلس_ساتورات": "seaborn.utils.saturate",
    "سيبورن_وتيلس_سي": "seaborn.utils.ci",
    "سيبورن_وتيلس_سي_إلى_يرسيز": "seaborn.utils.ci_to_errsize",
    "سيبورن_وتيلس_ضبط_هلس_قيم": "seaborn.utils.set_hls_values",
    "سيبورن_وتيلس_لوكاتور_إلى_ليجيند_ينتريس": "seaborn.utils.locator_to_legend_entries",
    "سيبورن_وتيلس_موف_ليجيند": "seaborn.utils.move_legend",
    "سيبورن_ويدجيتس_تشوس_دارك_باليت": "seaborn.widgets.choose_dark_palette",
    "سيبورن_ويدجيتس_تشوس_ديفيرجينج_باليت": "seaborn.widgets.choose_diverging_palette",
    "سيبورن_ويدجيتس_تشوس_كوبيهيليكس_باليت": "seaborn.widgets.choose_cubehelix_palette",
    "سيبورن_ويدجيتس_تشوس_كولوربريوير_باليت": "seaborn.widgets.choose_colorbrewer_palette",
    "سيبورن_ويدجيتس_تشوس_ليغت_باليت": "seaborn.widgets.choose_light_palette",
    "سيبورن_ويدجيتس_ينتيراكت": "seaborn.widgets.interact",
    "سيبورن_يكستيرنال_ابديرس_وسير_ذاكرة_مؤقتة_دير": "seaborn.external.appdirs.user_cache_dir",
    "سيبورن_يكستيرنال_دوكسكراب_باراميتير": "seaborn.external.docscrape.Parameter",
    "سيبورن_يكستيرنال_دوكسكراب_بارس_خطأ": "seaborn.external.docscrape.ParseError",
    "سيبورن_يكستيرنال_دوكسكراب_ديدينت_أسطر": "seaborn.external.docscrape.dedent_lines",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير": "seaborn.external.docscrape.Reader",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_ابحث_التالي_نون_يمبتي_سطر": "seaborn.external.docscrape.Reader.seek_next_non_empty_line",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_اطّلع": "seaborn.external.docscrape.Reader.peek",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_اقرأ": "seaborn.external.docscrape.Reader.read",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_اقرأ_إلى_التالي_ونيندينتيد_سطر": "seaborn.external.docscrape.Reader.read_to_next_unindented_line",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_اقرأ_إلى_التالي_يمبتي_سطر": "seaborn.external.docscrape.Reader.read_to_next_empty_line",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_اقرأ_إلى_شرط": "seaborn.external.docscrape.Reader.read_to_condition",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_ريسيت": "seaborn.external.docscrape.Reader.reset",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_هل_يمبتي": "seaborn.external.docscrape.Reader.is_empty",
    "سيبورن_يكستيرنال_دوكسكراب_ريدير_يوف": "seaborn.external.docscrape.Reader.eof",
    "سيبورن_يكستيرنال_دوكسكراب_ستريب_بلانك_أسطر": "seaborn.external.docscrape.strip_blank_lines",
    "سيبورن_يكستيرنال_دوكسكراب_فونكتيون_دوك": "seaborn.external.docscrape.FunctionDoc",
    "سيبورن_يكستيرنال_دوكسكراب_فونكتيون_دوك_جلب_فونك": "seaborn.external.docscrape.FunctionDoc.get_func",
    "سيبورن_يكستيرنال_دوكسكراب_كلاس_دوك": "seaborn.external.docscrape.ClassDoc",
    "سيبورن_يكستيرنال_دوكسكراب_نومبي_دوك_نص": "seaborn.external.docscrape.NumpyDocString",
    "سيبورن_يكستيرنال_دوكسكراب_هيدير": "seaborn.external.docscrape.header",
    "سيبورن_يكستيرنال_دوكسكراب_يندينت": "seaborn.external.docscrape.indent",
    "سيبورن_يكستيرنال_فيرسيون_فيرسيون": "seaborn.external.version.Version",
    "سيبورن_يكستيرنال_فيرسيون_نيجاتيف_ينفينيتي_نوع": "seaborn.external.version.NegativeInfinityType",
    "سيبورن_يكستيرنال_فيرسيون_ينفاليد_فيرسيون": "seaborn.external.version.InvalidVersion",
    "سيبورن_يكستيرنال_فيرسيون_ينفينيتي_نوع": "seaborn.external.version.InfinityType",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد": "seaborn.external.kde.gaussian_kde",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_بدف": "seaborn.external.kde.gaussian_kde.pdf",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_سكوتس_عامل": "seaborn.external.kde.gaussian_kde.scotts_factor",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_سيلفيرمان_عامل": "seaborn.external.kde.gaussian_kde.silverman_factor",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_ضبط_باندويدث": "seaborn.external.kde.gaussian_kde.set_bandwidth",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_كوفاريانك_عامل": "seaborn.external.kde.gaussian_kde.covariance_factor",
    "سيبورن_يكستيرنال_كد_جاوسيان_كد_يفالوات": "seaborn.external.kde.gaussian_kde.evaluate",
    "سيبورن_يكستيرنال_هوسل_أقصى_تشروما": "seaborn.external.husl.max_chroma",
    "سيبورن_يكستيرنال_هوسل_أقصى_تشروما_باستيل": "seaborn.external.husl.max_chroma_pastel",
    "سيبورن_يكستيرنال_هوسل_إلى_لينير": "seaborn.external.husl.to_linear",
    "سيبورن_يكستيرنال_هوسل_دوت_ضرب": "seaborn.external.husl.dot_product",
    "سيبورن_يكستيرنال_هوسل_رجب_إلى_كسيز": "seaborn.external.husl.rgb_to_xyz",
    "سيبورن_يكستيرنال_هوسل_رجب_إلى_لتش": "seaborn.external.husl.rgb_to_lch",
    "سيبورن_يكستيرنال_هوسل_رجب_إلى_هوسل": "seaborn.external.husl.rgb_to_husl",
    "سيبورن_يكستيرنال_هوسل_رجب_إلى_هوسلب": "seaborn.external.husl.rgb_to_huslp",
    "سيبورن_يكستيرنال_هوسل_رجب_إلى_هيكس": "seaborn.external.husl.rgb_to_hex",
    "سيبورن_يكستيرنال_هوسل_رجب_بريبار": "seaborn.external.husl.rgb_prepare",
    "سيبورن_يكستيرنال_هوسل_ف": "seaborn.external.husl.f",
    "سيبورن_يكستيرنال_هوسل_ف_ينف": "seaborn.external.husl.f_inv",
    "سيبورن_يكستيرنال_هوسل_فروم_لينير": "seaborn.external.husl.from_linear",
    "سيبورن_يكستيرنال_هوسل_كسيز_إلى_رجب": "seaborn.external.husl.xyz_to_rgb",
    "سيبورن_يكستيرنال_هوسل_كسيز_إلى_لوف": "seaborn.external.husl.xyz_to_luv",
    "سيبورن_يكستيرنال_هوسل_لتش_إلى_رجب": "seaborn.external.husl.lch_to_rgb",
    "سيبورن_يكستيرنال_هوسل_لتش_إلى_لوف": "seaborn.external.husl.lch_to_luv",
    "سيبورن_يكستيرنال_هوسل_لتش_إلى_هوسل": "seaborn.external.husl.lch_to_husl",
    "سيبورن_يكستيرنال_هوسل_لتش_إلى_هوسلب": "seaborn.external.husl.lch_to_huslp",
    "سيبورن_يكستيرنال_هوسل_لوف_إلى_كسيز": "seaborn.external.husl.luv_to_xyz",
    "سيبورن_يكستيرنال_هوسل_لوف_إلى_لتش": "seaborn.external.husl.luv_to_lch",
    "سيبورن_يكستيرنال_هوسل_هوسل_إلى_رجب": "seaborn.external.husl.husl_to_rgb",
    "سيبورن_يكستيرنال_هوسل_هوسل_إلى_لتش": "seaborn.external.husl.husl_to_lch",
    "سيبورن_يكستيرنال_هوسل_هوسل_إلى_هيكس": "seaborn.external.husl.husl_to_hex",
    "سيبورن_يكستيرنال_هوسل_هوسلب_إلى_رجب": "seaborn.external.husl.huslp_to_rgb",
    "سيبورن_يكستيرنال_هوسل_هوسلب_إلى_لتش": "seaborn.external.husl.huslp_to_lch",
    "سيبورن_يكستيرنال_هوسل_هوسلب_إلى_هيكس": "seaborn.external.husl.huslp_to_hex",
    "سيبورن_يكستيرنال_هوسل_هيكس_إلى_رجب": "seaborn.external.husl.hex_to_rgb",
    "سيبورن_يكستيرنال_هوسل_هيكس_إلى_هوسل": "seaborn.external.husl.hex_to_husl",
    "سيبورن_يكستيرنال_هوسل_هيكس_إلى_هوسلب": "seaborn.external.husl.hex_to_huslp",
}

SEABORN_CONSTS = {
    "سيبورن_وتيلس_داتاسيت_NAMES_URL": "seaborn.utils.DATASET_NAMES_URL",
    "سيبورن_وتيلس_داتاسيت_ساورك": "seaborn.utils.DATASET_SOURCE",
    "سيبورن_يكستيرنال_فيرسيون_فيرسيون_باتيرن": "seaborn.external.version.VERSION_PATTERN",
}

IMPORT_MODULES = ['seaborn', 'seaborn.algorithms', 'seaborn.axisgrid', 'seaborn.categorical', 'seaborn.distributions', 'seaborn.external.appdirs', 'seaborn.external.docscrape', 'seaborn.external.husl', 'seaborn.external.kde', 'seaborn.external.version', 'seaborn.matrix', 'seaborn.miscplot', 'seaborn.palettes', 'seaborn.rcmod', 'seaborn.regression', 'seaborn.relational', 'seaborn.utils', 'seaborn.widgets']
IMPORT_CHECK = r"(?<![\w.])(?:seaborn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEABORN_HELP = [
    "# seaborn - رسوم إحصائية",
]

_SEABORN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _seaborn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEABORN_CONSTS:
        return SEABORN_CONSTS[word]
    if word in SEABORN_FUNCS:
        return SEABORN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEABORN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEABORN_TOKEN.sub(_seaborn_replace, text)
