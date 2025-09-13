from abc import ABC, abstractmethod

class OldAPIService:
    """Simula uma API legada que retorna dados em formato específico"""
    def get_user_data(self, user_id: int) -> dict:
        return {
            "usr_id": user_id,
            "usr_nm": "João Silva",
            "usr_email": "joao@email.com",
            "usr_age": 30,
            "usr_status": "A",  # A = Ativo
            "usr_created": "2020-01-15",
            "usr_type": 1  # 1 = Admin, 2 = User
        }

class ModernAPIInterface(ABC):
    """Interface que nossa aplicação espera"""
    @abstractmethod
    def get_user_info(self, user_id: int) -> dict:
        pass

class APIAdapter(ModernAPIInterface):
    def __init__(self, old_api: OldAPIService):
        self._old_api = old_api

    def get_user_info(self, user_id: int) -> dict:
        old_data = self._old_api.get_user_data(user_id)
        return {
            "id": old_data["usr_id"],
            "name": old_data["usr_nm"],
            "email": old_data["usr_email"],
            "age": old_data["usr_age"],
            "is_active": old_data["usr_status"] == "A",
            "created_at": old_data["usr_created"],
            "role": "admin" if old_data["usr_type"] == 1 else "user",
            "profile_complete": True,
            "last_login": "2024-09-11"
        }
