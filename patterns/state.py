from enum import Enum
from abc import ABC, abstractmethod

class OrderState(Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class OrderStateHandler(ABC):
    @abstractmethod
    def handle_action(self, action: str) -> dict:
        pass

class PendingState(OrderStateHandler):
    def handle_action(self, action: str) -> dict:
        if action == "confirm":
            return {
                "success": True,
                "new_state": OrderState.PROCESSING.value,
                "message": "📋 Pedido confirmado! Iniciando processamento...",
                "available_actions": ["cancel"]
            }
        elif action == "cancel":
            return {
                "success": True,
                "new_state": OrderState.CANCELLED.value,
                "message": "❌ Pedido cancelado",
                "available_actions": []
            }
        return {"success": False, "message": "Ação não permitida no estado pendente"}

class ProcessingState(OrderStateHandler):
    def handle_action(self, action: str) -> dict:
        if action == "ship":
            return {
                "success": True,
                "new_state": OrderState.SHIPPED.value,
                "message": "📦 Pedido enviado! Código de rastreamento: BR123456789",
                "available_actions": ["deliver"]
            }
        elif action == "cancel":
            return {
                "success": True,
                "new_state": OrderState.CANCELLED.value,
                "message": "❌ Pedido cancelado durante processamento",
                "available_actions": []
            }
        return {"success": False, "message": "Ação não permitida no estado processando"}

class ShippedState(OrderStateHandler):
    def handle_action(self, action: str) -> dict:
        if action == "deliver":
            return {
                "success": True,
                "new_state": OrderState.DELIVERED.value,
                "message": "✅ Pedido entregue com sucesso!",
                "available_actions": []
            }
        return {"success": False, "message": "Ação não permitida no estado enviado"}

class DeliveredState(OrderStateHandler):
    def handle_action(self, action: str) -> dict:
        return {"success": False, "message": "Pedido já foi entregue"}

class CancelledState(OrderStateHandler):
    def handle_action(self, action: str) -> dict:
        return {"success": False, "message": "Pedido foi cancelado"}

class Order:
    def __init__(self):
        self.state = OrderState.PENDING
        self.state_handlers = {
            OrderState.PENDING: PendingState(),
            OrderState.PROCESSING: ProcessingState(),
            OrderState.SHIPPED: ShippedState(),
            OrderState.DELIVERED: DeliveredState(),
            OrderState.CANCELLED: CancelledState()
        }

    def execute_action(self, action: str) -> dict:
        handler = self.state_handlers[self.state]
        result = handler.handle_action(action)

        if result.get("success") and "new_state" in result:
            self.state = OrderState(result["new_state"])

        result["current_state"] = self.state.value
        return result

    def get_status(self) -> dict:
        available_actions = []
        if self.state == OrderState.PENDING:
            available_actions = ["confirm", "cancel"]
        elif self.state == OrderState.PROCESSING:
            available_actions = ["ship", "cancel"]
        elif self.state == OrderState.SHIPPED:
            available_actions = ["deliver"]

        return {
            "state": self.state.value,
            "available_actions": available_actions
        }
