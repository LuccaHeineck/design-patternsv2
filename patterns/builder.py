class Report:
    def __init__(self):
        self.title = ""
        self.format = ""
        self.data_source = ""
        self.filters = []
        self.charts = []
        self.export_format = ""
        self.schedule = ""

    def to_dict(self):
        return {
            "title": self.title,
            "format": self.format,
            "data_source": self.data_source,
            "filters": self.filters,
            "charts": self.charts,
            "export_format": self.export_format,
            "schedule": self.schedule,
            "estimated_time": len(self.charts) * 2 + len(self.filters) * 1 + 3,
        }

class ReportBuilder:
    def __init__(self):
        self.reset()

    def reset(self):
        self._report = Report()
        return self

    def set_title(self, title: str):
        self._report.title = title
        return self

    def set_format(self, format_type: str):
        self._report.format = format_type
        return self

    def set_data_source(self, source: str):
        self._report.data_source = source
        return self

    def add_filter(self, filter_name: str):
        self._report.filters.append(filter_name)
        return self

    def add_chart(self, chart_type: str):
        self._report.charts.append(chart_type)
        return self

    def set_export_format(self, export_format: str):
        self._report.export_format = export_format
        return self

    def set_schedule(self, schedule: str):
        self._report.schedule = schedule
        return self

    def build(self) -> Report:
        result = self._report
        self.reset()
        return result
