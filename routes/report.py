from flask import Blueprint, jsonify, request
from services import report_builder

report_bp = Blueprint('report', __name__)

@report_bp.route('/api/report', methods=['POST'])
def build_report():
    data = request.json or {}

    builder = report_builder.reset()

    if 'title' in data:
        builder.set_title(data['title'])
    if 'format' in data:
        builder.set_format(data['format'])
    if 'data_source' in data:
        builder.set_data_source(data['data_source'])
    if 'filters' in data:
        for filter_item in data['filters']:
            builder.add_filter(filter_item)
    if 'charts' in data:
        for chart in data['charts']:
            builder.add_chart(chart)
    if 'export_format' in data:
        builder.set_export_format(data['export_format'])
    if 'schedule' in data:
        builder.set_schedule(data['schedule'])

    report = builder.build()
    return jsonify(report.to_dict())
