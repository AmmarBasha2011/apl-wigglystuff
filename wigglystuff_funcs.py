"""مولّد تلقائياً — مكتبة wigglystuff لـ APL.

مكتبة wigglystuff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wigglystuff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WIGGLYSTUFF_FUNCS = {
    "ويجليستوف_ابي_دوك_ابي_دوك": "wigglystuff.api_doc.ApiDoc",
    "ويجليستوف_ابي_دوك_ابي_دوك_إلى_ماركدون": "wigglystuff.api_doc.ApiDoc.to_markdown",
    "ويجليستوف_اسينك_فلو_اسينك_فلو": "wigglystuff.async_flow.AsyncFlow",
    "ويجليستوف_اسينك_فلو_اسينك_فلو_تراك": "wigglystuff.async_flow.AsyncFlow.trace",
    "ويجليستوف_اسينك_فلو_اسينك_فلو_شغّل": "wigglystuff.async_flow.AsyncFlow.run",
    "ويجليستوف_اسينك_فلو_اسينك_فلو_لوجير": "wigglystuff.async_flow.AsyncFlowLogger",
    "ويجليستوف_اسينك_فلو_اسينك_فلو_لوجير_نو_مس": "wigglystuff.async_flow.AsyncFlowLogger.now_ms",
    "ويجليستوف_التير_ويدجيت_التير_ويدجيت": "wigglystuff.altair_widget.AltairWidget",
    "ويجليستوف_انسخ_إلى_كليبورد_انسخ_إلى_كليبورد": "wigglystuff.copy_to_clipboard.CopyToClipboard",
    "ويجليستوف_انوتاتيون_انوتاتيون_ويدجيت": "wigglystuff.annotation.AnnotationWidget",
    "ويجليستوف_باراليل_كوردس_باراليل_كورديناتيس": "wigglystuff.parallel_coords.ParallelCoordinates",
    "ويجليستوف_باراليل_كوردس_باراليل_كورديناتيس_استثناء": "wigglystuff.parallel_coords.ParallelCoordinates.exclude",
    "ويجليستوف_باراليل_كوردس_باراليل_كورديناتيس_ريستور": "wigglystuff.parallel_coords.ParallelCoordinates.restore",
    "ويجليستوف_باراليل_كوردس_باراليل_كورديناتيس_كيب": "wigglystuff.parallel_coords.ParallelCoordinates.keep",
    "ويجليستوف_بلي_سليدير_بلي_سليدير": "wigglystuff.play_slider.PlaySlider",
    "ويجليستوف_بيب_بيب": "wigglystuff.pip.Pip",
    "ويجليستوف_بيزير_كورف_بيزير_كورف": "wigglystuff.bezier_curve.BezierCurve",
    "ويجليستوف_بيزير_كورف_بيزير_كورف_عينة": "wigglystuff.bezier_curve.BezierCurve.sample",
    "ويجليستوف_بيزير_كورف_بيزير_كورف_كورينت_بوينت": "wigglystuff.bezier_curve.BezierCurve.current_point",
    "ويجليستوف_بينت_أساس_64_إلى_بيل": "wigglystuff.paint.base64_to_pil",
    "ويجليستوف_بينت_إنشاء_يمبتي_يماج": "wigglystuff.paint.create_empty_image",
    "ويجليستوف_بينت_بيل_إلى_أساس_64": "wigglystuff.paint.pil_to_base64",
    "ويجليستوف_بينت_بينت": "wigglystuff.paint.Paint",
    "ويجليستوف_بينت_بينت_جلب_أساس_64": "wigglystuff.paint.Paint.get_base64",
    "ويجليستوف_بينت_بينت_جلب_بيل": "wigglystuff.paint.Paint.get_pil",
    "ويجليستوف_بينت_بينت_ريبلاك_ويث_بيل": "wigglystuff.paint.Paint.replace_with_pil",
    "ويجليستوف_بينت_ينبوت_إلى_بيل": "wigglystuff.paint.input_to_pil",
    "ويجليستوف_تالك_ويبكيت_سبيتش_إلى_نص_ويدجيت": "wigglystuff.talk.WebkitSpeechToTextWidget",
    "ويجليستوف_تانجل_تانجل_تشويك": "wigglystuff.tangle.TangleChoice",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون": "wigglystuff.tangle.TangleDistribution",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون_بدف": "wigglystuff.tangle.TangleDistribution.pdf",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون_بف": "wigglystuff.tangle.TangleDistribution.ppf",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون_بمف": "wigglystuff.tangle.TangleDistribution.pmf",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون_عينة": "wigglystuff.tangle.TangleDistribution.sample",
    "ويجليستوف_تانجل_تانجل_ديستريبوتيون_كدف": "wigglystuff.tangle.TangleDistribution.cdf",
    "ويجليستوف_تانجل_تانجل_سليدير": "wigglystuff.tangle.TangleSlider",
    "ويجليستوف_تانجل_تانجل_سيليكت": "wigglystuff.tangle.TangleSelect",
    "ويجليستوف_تانجل_فونكتيون_تانجل_فونكتيون": "wigglystuff.tangle_function.TangleFunction",
    "ويجليستوف_تانجل_لاتيكس_تانجل_لاتيكس": "wigglystuff.tangle_latex.TangleLatex",
    "ويجليستوف_تراك_عرض_استدعاء_إلى_قاموس": "wigglystuff.trace_view.call_to_dict",
    "ويجليستوف_تراك_عرض_تراك_عرض": "wigglystuff.trace_view.TraceView",
    "ويجليستوف_تراك_عرض_تراك_عرض_أضف_سبانس": "wigglystuff.trace_view.TraceView.add_spans",
    "ويجليستوف_تراك_عرض_تراك_عرض_امسح": "wigglystuff.trace_view.TraceView.clear",
    "ويجليستوف_تراك_عرض_تراك_عرض_سبان_بروسيسور": "wigglystuff.trace_view.TraceView.span_processor",
    "ويجليستوف_تراك_عرض_تراك_عرض_فروم_سبانس": "wigglystuff.trace_view.TraceView.from_spans",
    "ويجليستوف_تراك_عرض_تراك_عرض_فروم_وتلب": "wigglystuff.trace_view.TraceView.from_otlp",
    "ويجليستوف_تراك_عرض_تراك_عرض_فروم_ويف": "wigglystuff.trace_view.TraceView.from_weave",
    "ويجليستوف_تراك_عرض_تراك_عرض_كابتور_ويف": "wigglystuff.trace_view.TraceView.capture_weave",
    "ويجليستوف_تراك_عرض_سبان_إلى_قاموس": "wigglystuff.trace_view.span_to_dict",
    "ويجليستوف_تراك_عرض_سبانس_فروم_وتلب": "wigglystuff.trace_view.spans_from_otlp",
    "ويجليستوف_تريماب_تريماب": "wigglystuff.treemap.Treemap",
    "ويجليستوف_تريماب_تريماب_فروم_باثس": "wigglystuff.treemap.Treemap.from_paths",
    "ويجليستوف_تريماب_تريماب_فروم_داتافرام": "wigglystuff.treemap.Treemap.from_dataframe",
    "ويجليستوف_تريماب_تريماب_فروم_ريكوردس": "wigglystuff.treemap.Treemap.from_records",
    "ويجليستوف_تشارت_بوك_تشارت_بوك": "wigglystuff.chart_puck.ChartPuck",
    "ويجليستوف_تشارت_بوك_تشارت_بوك_ريدراو": "wigglystuff.chart_puck.ChartPuck.redraw",
    "ويجليستوف_تشارت_بوك_تشارت_بوك_فروم_رد_نداء": "wigglystuff.chart_puck.ChartPuck.from_callback",
    "ويجليستوف_تشارت_بوك_تشارت_بوك_يكسبورت_كمينس": "wigglystuff.chart_puck.ChartPuck.export_kmeans",
    "ويجليستوف_تشارت_بوك_فيج_إلى_أساس_64": "wigglystuff.chart_puck.fig_to_base64",
    "ويجليستوف_تشارت_بوك_يكستراكت_اكسيس_معلومات": "wigglystuff.chart_puck.extract_axes_info",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت": "wigglystuff.chart_select.ChartSelect",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_امسح": "wigglystuff.chart_select.ChartSelect.clear",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_جلب_باوندس": "wigglystuff.chart_select.ChartSelect.get_bounds",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_جلب_فيرتيسيس": "wigglystuff.chart_select.ChartSelect.get_vertices",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_جلب_ماسك": "wigglystuff.chart_select.ChartSelect.get_mask",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_جلب_ينديسيس": "wigglystuff.chart_select.ChartSelect.get_indices",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_ريدراو": "wigglystuff.chart_select.ChartSelect.redraw",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_فروم_رد_نداء": "wigglystuff.chart_select.ChartSelect.from_callback",
    "ويجليستوف_تشارت_سيليكت_تشارت_سيليكت_يحتوي_بوينت": "wigglystuff.chart_select.ChartSelect.contains_point",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت": "wigglystuff.chart_multi_select.ChartMultiSelect",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_امسح": "wigglystuff.chart_multi_select.ChartMultiSelect.clear",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_جلب_لابيلس": "wigglystuff.chart_multi_select.ChartMultiSelect.get_labels",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_جلب_ماسك": "wigglystuff.chart_multi_select.ChartMultiSelect.get_mask",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_جلب_ينديسيس": "wigglystuff.chart_multi_select.ChartMultiSelect.get_indices",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_ريدراو": "wigglystuff.chart_multi_select.ChartMultiSelect.redraw",
    "ويجليستوف_تشارت_مولتي_سيليكت_تشارت_مولتي_سيليكت_فروم_رد_نداء": "wigglystuff.chart_multi_select.ChartMultiSelect.from_callback",
    "ويجليستوف_ثري_ويدجيت_ثري_ويدجيت": "wigglystuff.three_widget.ThreeWidget",
    "ويجليستوف_ثري_ويدجيت_ثري_ويدجيت_بدء_دوّر": "wigglystuff.three_widget.ThreeWidget.start_rotate",
    "ويجليستوف_ثري_ويدجيت_ثري_ويدجيت_حدّث_بوينتس": "wigglystuff.three_widget.ThreeWidget.update_points",
    "ويجليستوف_جاميباد_جاميباد_ويدجيت": "wigglystuff.gamepad.GamepadWidget",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت": "wigglystuff.graph_widget.GraphWidget",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_أضف_نود": "wigglystuff.graph_widget.GraphWidget.add_node",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_أضف_يدج": "wigglystuff.graph_widget.GraphWidget.add_edge",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_اتاتش_نود": "wigglystuff.graph_widget.GraphWidget.attach_node",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_احذف_نود": "wigglystuff.graph_widget.GraphWidget.remove_node",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_احذف_يدج": "wigglystuff.graph_widget.GraphWidget.remove_edge",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_امسح_سيليكتيون": "wigglystuff.graph_widget.GraphWidget.clear_selection",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_جلب_ادجاسينسي_ماتريكس": "wigglystuff.graph_widget.GraphWidget.get_adjacency_matrix",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_جلب_سيليكتيد_نود_بيانات": "wigglystuff.graph_widget.GraphWidget.get_selected_node_data",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_جلب_سيليكتيد_يدج_بيانات": "wigglystuff.graph_widget.GraphWidget.get_selected_edge_data",
    "ويجليستوف_جراف_ويدجيت_جراف_ويدجيت_ديتاتش_نود": "wigglystuff.graph_widget.GraphWidget.detach_node",
    "ويجليستوف_جريد_دراو_جريد_دراو": "wigglystuff.grid_draw.GridDraw",
    "ويجليستوف_جريد_دراو_جريد_دراو_أضف_دوت": "wigglystuff.grid_draw.GridDraw.add_dot",
    "ويجليستوف_جريد_دراو_جريد_دراو_أضف_سطر": "wigglystuff.grid_draw.GridDraw.add_line",
    "ويجليستوف_جريد_دراو_جريد_دراو_امسح": "wigglystuff.grid_draw.GridDraw.clear",
    "ويجليستوف_حالة_فيوير_حالة_فيوير": "wigglystuff.state_viewer.StateViewer",
    "ويجليستوف_دريفير_تاور_دريفير_تاور": "wigglystuff.driver_tour.DriverTour",
    "ويجليستوف_ريدجيلين_تشارت_ريدجيلين_تشارت": "wigglystuff.ridgeline_chart.RidgelineChart",
    "ويجليستوف_زوج_بلوت_زوج_بلوت": "wigglystuff.pair_plot.PairPlot",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_استثناء": "wigglystuff.pair_plot.PairPlot.exclude",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_امسح_سيليكتيون": "wigglystuff.pair_plot.PairPlot.clear_selection",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_جلب_اكتيف_ماسك": "wigglystuff.pair_plot.PairPlot.get_active_mask",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_جلب_ماسك": "wigglystuff.pair_plot.PairPlot.get_mask",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_جلب_ينديسيس": "wigglystuff.pair_plot.PairPlot.get_indices",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_ريسيت": "wigglystuff.pair_plot.PairPlot.reset",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_ضبط_بيانات": "wigglystuff.pair_plot.PairPlot.set_data",
    "ويجليستوف_زوج_بلوت_زوج_بلوت_كيب": "wigglystuff.pair_plot.PairPlot.keep",
    "ويجليستوف_سبلين_دراو_سبلين_دراو": "wigglystuff.spline_draw.SplineDraw",
    "ويجليستوف_سبلين_دراو_سبلين_دراو_ريدراو": "wigglystuff.spline_draw.SplineDraw.redraw",
    "ويجليستوف_سكاتير_سجل_سكاتير_سجل": "wigglystuff.scatter_log.ScatterLog",
    "ويجليستوف_سكاتير_سجل_سكاتير_سجل_ألحق": "wigglystuff.scatter_log.ScatterLog.append",
    "ويجليستوف_سكاتير_سجل_سكاتير_سجل_امسح": "wigglystuff.scatter_log.ScatterLog.clear",
    "ويجليستوف_سكاتير_ويدجيت_سكاتير_ويدجيت": "wigglystuff.scatter_widget.ScatterWidget",
    "ويجليستوف_سليدير_2_د_سليدير_2_D": "wigglystuff.slider2d.Slider2D",
    "ويجليستوف_سورتابل_قائمة_سورتابل_قائمة": "wigglystuff.sortable_list.SortableList",
    "ويجليستوف_سيركولار_سليدير_سيركولار_سليدير": "wigglystuff.circular_slider.CircularSlider",
    "ويجليستوف_سيركولار_سليدير_سيركولار_مدى_سليدير": "wigglystuff.circular_slider.CircularRangeSlider",
    "ويجليستوف_سيل_تاور_سيل_تاور": "wigglystuff.cell_tour.CellTour",
    "ويجليستوف_فادير_فادير": "wigglystuff.fader.Fader",
    "ويجليستوف_فرام_بلير_فرام_بلير": "wigglystuff.frame_player.FramePlayer",
    "ويجليستوف_فرام_بلير_فرام_بلير_ضبط_فراميس": "wigglystuff.frame_player.FramePlayer.set_frames",
    "ويجليستوف_فلوتينج_بانيل_فلوتينج_بانيل": "wigglystuff.floating_panel.FloatingPanel",
    "ويجليستوف_فورمولا_انيماتيون_فورمولا_انيماتيون": "wigglystuff.formula_animation.FormulaAnimation",
    "ويجليستوف_فورمولا_داج_فورمولا_DAG": "wigglystuff.formula_dag.FormulaDAG",
    "ويجليستوف_فورمولا_داج_فورمولا_DAG_إلى_هتمل": "wigglystuff.formula_dag.FormulaDAG.to_html",
    "ويجليستوف_فورمولا_داج_فورمولا_DAG_دونستريم": "wigglystuff.formula_dag.FormulaDAG.downstream",
    "ويجليستوف_فورمولا_داج_فورمولا_DAG_ساف": "wigglystuff.formula_dag.FormulaDAG.save",
    "ويجليستوف_فورمولا_داج_فورمولا_DAG_وبستريم": "wigglystuff.formula_dag.FormulaDAG.upstream",
    "ويجليستوف_فيت_بروجريس_فيت_بروجريس": "wigglystuff.fit_progress.FitProgress",
    "ويجليستوف_فيت_بروجريس_فيت_بروجريس_امسح": "wigglystuff.fit_progress.FitProgress.clear",
    "ويجليستوف_فيت_بروجريس_فيت_بروجريس_فيت": "wigglystuff.fit_progress.FitProgress.fit",
    "ويجليستوف_كنوب_كنوب": "wigglystuff.knob.Knob",
    "ويجليستوف_كوب_ويدجيت_كوب_ويدجيت": "wigglystuff.cube_widget.CubeWidget",
    "ويجليستوف_كوب_ويدجيت_كوب_ويدجيت_ريسيت": "wigglystuff.cube_widget.CubeWidget.reset",
    "ويجليستوف_كوب_ويدجيت_كوب_ويدجيت_قفل_اكسيس": "wigglystuff.cube_widget.CubeWidget.lock_axis",
    "ويجليستوف_كوب_ويدجيت_كوب_ويدجيت_ونلوك_اكسيس": "wigglystuff.cube_widget.CubeWidget.unlock_axis",
    "ويجليستوف_كورف_يديتور_كورف_يديتور": "wigglystuff.curve_editor.CurveEditor",
    "ويجليستوف_كورف_يديتور_كورف_يديتور_كورينت_بوينت": "wigglystuff.curve_editor.CurveEditor.current_point",
    "ويجليستوف_كولور_بيكير_كولور_بيكير": "wigglystuff.color_picker.ColorPicker",
    "ويجليستوف_كيستروك_كيستروك_ويدجيت": "wigglystuff.keystroke.KeystrokeWidget",
    "ويجليستوف_ليف_يديت_ليف_يديت": "wigglystuff.live_edit.LiveEdit",
    "ويجليستوف_ليف_يديت_ليف_يديت_فروم_بيتيست": "wigglystuff.live_edit.LiveEdit.from_pytest",
    "ويجليستوف_ليف_يديت_ليف_يديت_ينسبيكت_شغّل": "wigglystuff.live_edit.LiveEdit.inspect_run",
    "ويجليستوف_ليف_يديت_ينسبيكت_شغّل": "wigglystuff.live_edit.inspect_run",
    "ويجليستوف_ماتريكس_ماتريكس": "wigglystuff.matrix.Matrix",
    "ويجليستوف_مانيم_ويب_مانيم_ويب": "wigglystuff.manim_web.ManimWeb",
    "ويجليستوف_مودول_تري_مودول_تري_ويدجيت": "wigglystuff.module_tree.ModuleTreeWidget",
    "ويجليستوف_ميدي_بوتون_ميدي_بوتون": "wigglystuff.midi_button.MidiButton",
    "ويجليستوف_نص_كومبار_نص_كومبار": "wigglystuff.text_compare.TextCompare",
    "ويجليستوف_نيستيد_تابل_نيستيد_تابل": "wigglystuff.nested_table.NestedTable",
    "ويجليستوف_نيستيد_تابل_نيستيد_تابل_فروم_باثس": "wigglystuff.nested_table.NestedTable.from_paths",
    "ويجليستوف_نيستيد_تابل_نيستيد_تابل_فروم_داتافرام": "wigglystuff.nested_table.NestedTable.from_dataframe",
    "ويجليستوف_نيستيد_تابل_نيستيد_تابل_فروم_ريكوردس": "wigglystuff.nested_table.NestedTable.from_records",
    "ويجليستوف_نيو_4_ج_ويدجيت_نيو_4_ج_ويدجيت": "wigglystuff.neo4j_widget.Neo4jWidget",
    "ويجليستوف_نيو_4_ج_ويدجيت_نيو_4_ج_ويدجيت_امسح": "wigglystuff.neo4j_widget.Neo4jWidget.clear",
    "ويجليستوف_نيو_4_ج_ويدجيت_نيو_4_ج_ويدجيت_جلب_سيليكتيد_ريلاتيونشيب_بيانات": "wigglystuff.neo4j_widget.Neo4jWidget.get_selected_relationship_data",
    "ويجليستوف_نيو_4_ج_ويدجيت_نيو_4_ج_ويدجيت_جلب_سيليكتيد_نود_بيانات": "wigglystuff.neo4j_widget.Neo4jWidget.get_selected_node_data",
    "ويجليستوف_نيو_4_ج_ويدجيت_نيو_4_ج_ويدجيت_شغّل_كويري": "wigglystuff.neo4j_widget.Neo4jWidget.run_query",
    "ويجليستوف_هتمل_HTML_ريفريش_ويدجيت": "wigglystuff.html.HTMLRefreshWidget",
    "ويجليستوف_هتمل_بروجريس_بار": "wigglystuff.html.ProgressBar",
    "ويجليستوف_هتمل_يماج_ريفريش_ويدجيت": "wigglystuff.html.ImageRefreshWidget",
    "ويجليستوف_هوفير_زوم_هوفير_زوم": "wigglystuff.hover_zoom.HoverZoom",
    "ويجليستوف_هوفير_زوم_هوفير_زوم_جلب_بيل_زوم": "wigglystuff.hover_zoom.HoverZoom.get_pil_zoom",
    "ويجليستوف_هوفير_سليدير_هوفير_سليدير": "wigglystuff.hover_slider.HoverSlider",
    "ويجليستوف_هيتماب_سيليكت_هيتماب_سيليكت": "wigglystuff.heatmap_select.HeatmapSelect",
    "ويجليستوف_هيتماب_سيليكت_هيتماب_سيليكت_امسح": "wigglystuff.heatmap_select.HeatmapSelect.clear",
    "ويجليستوف_هيتماب_سيليكت_هيتماب_سيليكت_ضبط_يماج": "wigglystuff.heatmap_select.HeatmapSelect.set_image",
    "ويجليستوف_هيتماب_سيليكت_هيتماب_سيليكت_كس_عند": "wigglystuff.heatmap_select.HeatmapSelect.x_at",
    "ويجليستوف_هيتماب_سيليكت_هيتماب_سيليكت_ي_عند": "wigglystuff.heatmap_select.HeatmapSelect.y_at",
    "ويجليستوف_هينت_هينت": "wigglystuff.hint.Hint",
    "ويجليستوف_وبسيرفابل_بلوت_وبسيرفابل_بلوت": "wigglystuff.observable_plot.ObservablePlot",
    "ويجليستوف_وتيلس_التير_2_سفج": "wigglystuff.utils.altair2svg",
    "ويجليستوف_وتيلس_ريفريش_التير": "wigglystuff.utils.refresh_altair",
    "ويجليستوف_وتيلس_ريفريش_ماتبلوتليب": "wigglystuff.utils.refresh_matplotlib",
    "ويجليستوف_وتيلس_فوريكاست_تشارت": "wigglystuff.utils.forecast_chart",
    "ويجليستوف_ويبكام_كابتور_ويبكام_كابتور": "wigglystuff.webcam_capture.WebcamCapture",
    "ويجليستوف_ويبكام_كابتور_ويبكام_كابتور_جلب_بايتات": "wigglystuff.webcam_capture.WebcamCapture.get_bytes",
    "ويجليستوف_ويبكام_كابتور_ويبكام_كابتور_جلب_بيل": "wigglystuff.webcam_capture.WebcamCapture.get_pil",
    "ويجليستوف_ويدجيت_داج_ويدجيت_DAG": "wigglystuff.widget_dag.WidgetDAG",
    "ويجليستوف_ويدجيت_داج_ويدجيت_DAG_فروم_ويدجيتس": "wigglystuff.widget_dag.WidgetDAG.from_widgets",
    "ويجليستوف_ويدجيت_فلو_ويدجيت_فلو": "wigglystuff.widget_flow.WidgetFlow",
    "ويجليستوف_ويدجيت_فلو_ويدجيت_فلو_دونستريم": "wigglystuff.widget_flow.WidgetFlow.downstream",
    "ويجليستوف_ويدجيت_فلو_ويدجيت_فلو_فروم_ويدجيتس": "wigglystuff.widget_flow.WidgetFlow.from_widgets",
    "ويجليستوف_ويدجيت_فلو_ويدجيت_فلو_وبستريم": "wigglystuff.widget_flow.WidgetFlow.upstream",
    "ويجليستوف_يدج_دراو_يدج_دراو": "wigglystuff.edge_draw.EdgeDraw",
    "ويجليستوف_يدج_دراو_يدج_دراو_جلب_ادجاسينسي_ماتريكس": "wigglystuff.edge_draw.EdgeDraw.get_adjacency_matrix",
    "ويجليستوف_يدج_دراو_يدج_دراو_جلب_نيغبورس": "wigglystuff.edge_draw.EdgeDraw.get_neighbors",
    "ويجليستوف_يدج_دراو_يدج_دراو_يملك_دورة": "wigglystuff.edge_draw.EdgeDraw.has_cycle",
    "ويجليستوف_يسم_ويدجيت_يسم_ويدجيت": "wigglystuff.esm_widget.EsmWidget",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو": "wigglystuff.excalidraw.Excalidraw",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_إلى_جسون": "wigglystuff.excalidraw.Excalidraw.to_json",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_جلب_بيل": "wigglystuff.excalidraw.Excalidraw.get_pil",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_جلب_سين": "wigglystuff.excalidraw.Excalidraw.get_scene",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_جلب_يماج_أساس_64": "wigglystuff.excalidraw.Excalidraw.get_image_base64",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_ساف": "wigglystuff.excalidraw.Excalidraw.save",
    "ويجليستوف_يكسكاليدراو_يكسكاليدراو_فروم_ملف": "wigglystuff.excalidraw.Excalidraw.from_file",
    "ويجليستوف_ينف_إعداد_ينف_إعداد": "wigglystuff.env_config.EnvConfig",
    "ويجليستوف_ينف_إعداد_ينف_إعداد_جلب": "wigglystuff.env_config.EnvConfig.get",
    "ويجليستوف_ينف_إعداد_ينف_إعداد_ريكوير_فاليد": "wigglystuff.env_config.EnvConfig.require_valid",
}

WIGGLYSTUFF_CONSTS = {
    "ويجليستوف_بينت_TYPE_تشيكينج": "wigglystuff.paint.TYPE_CHECKING",
    "ويجليستوف_بينت_افتراضي_WIDTH": "wigglystuff.paint.DEFAULT_WIDTH",
    "ويجليستوف_بينت_افتراضي_هيغت": "wigglystuff.paint.DEFAULT_HEIGHT",
    "ويجليستوف_تريماب_EMPTY_TREE_ERROR": "wigglystuff.treemap.EMPTY_TREE_ERROR",
    "ويجليستوف_تشارت_سيليكت_TYPE_تشيكينج": "wigglystuff.chart_select.TYPE_CHECKING",
    "ويجليستوف_تشارت_مولتي_سيليكت_TYPE_تشيكينج": "wigglystuff.chart_multi_select.TYPE_CHECKING",
    "ويجليستوف_سبلين_دراو_TYPE_تشيكينج": "wigglystuff.spline_draw.TYPE_CHECKING",
    "ويجليستوف_يدج_دراو_TYPE_تشيكينج": "wigglystuff.edge_draw.TYPE_CHECKING",
    "ويجليستوف_يكسكاليدراو_افتراضي_هيغت": "wigglystuff.excalidraw.DEFAULT_HEIGHT",
}

IMPORT_MODULES = ['wigglystuff', 'wigglystuff.altair_widget', 'wigglystuff.annotation', 'wigglystuff.api_doc', 'wigglystuff.async_flow', 'wigglystuff.bezier_curve', 'wigglystuff.cell_tour', 'wigglystuff.chart_multi_select', 'wigglystuff.chart_puck', 'wigglystuff.chart_select', 'wigglystuff.circular_slider', 'wigglystuff.color_picker', 'wigglystuff.copy_to_clipboard', 'wigglystuff.cube_widget', 'wigglystuff.curve_editor', 'wigglystuff.driver_tour', 'wigglystuff.edge_draw', 'wigglystuff.env_config', 'wigglystuff.esm_widget', 'wigglystuff.excalidraw', 'wigglystuff.fader', 'wigglystuff.fit_progress', 'wigglystuff.floating_panel', 'wigglystuff.formula_animation', 'wigglystuff.formula_dag', 'wigglystuff.frame_player', 'wigglystuff.gamepad', 'wigglystuff.graph_widget', 'wigglystuff.grid_draw', 'wigglystuff.heatmap_select', 'wigglystuff.hint', 'wigglystuff.hover_slider', 'wigglystuff.hover_zoom', 'wigglystuff.html', 'wigglystuff.keystroke', 'wigglystuff.knob', 'wigglystuff.live_edit', 'wigglystuff.manim_web', 'wigglystuff.matrix', 'wigglystuff.midi_button', 'wigglystuff.module_tree', 'wigglystuff.neo4j_widget', 'wigglystuff.nested_table', 'wigglystuff.observable_plot', 'wigglystuff.paint', 'wigglystuff.pair_plot', 'wigglystuff.parallel_coords', 'wigglystuff.pip', 'wigglystuff.play_slider', 'wigglystuff.ridgeline_chart', 'wigglystuff.scatter_log', 'wigglystuff.scatter_widget', 'wigglystuff.shape_display', 'wigglystuff.slider2d', 'wigglystuff.sortable_list', 'wigglystuff.spline_draw', 'wigglystuff.state_viewer', 'wigglystuff.talk', 'wigglystuff.tangle', 'wigglystuff.tangle_function', 'wigglystuff.tangle_latex', 'wigglystuff.text_compare', 'wigglystuff.three_widget', 'wigglystuff.trace_view', 'wigglystuff.treemap', 'wigglystuff.utils', 'wigglystuff.webcam_capture', 'wigglystuff.widget_dag', 'wigglystuff.widget_flow']
IMPORT_CHECK = r"(?<![\w.])(?:wigglystuff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WIGGLYSTUFF_HELP = [
    "# wigglystuff - مكتبة wigglystuff للغة APL",
]

_WIGGLYSTUFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wigglystuff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WIGGLYSTUFF_CONSTS:
        return WIGGLYSTUFF_CONSTS[word]
    if word in WIGGLYSTUFF_FUNCS:
        return WIGGLYSTUFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WIGGLYSTUFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WIGGLYSTUFF_TOKEN.sub(_wigglystuff_replace, text)
