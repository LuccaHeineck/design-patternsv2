from patterns.builder import ReportBuilder
from patterns.adapter import APIAdapter, OldAPIService
from patterns.state import Order
from patterns.strategy import GPSContext

gps_context = GPSContext()
report_builder = ReportBuilder()
api_adapter = APIAdapter(OldAPIService())
current_order = Order()

6