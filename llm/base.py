from abc import ABC, abstractmethod




class LLMProvider(ABC):

    @abstractmethod
    def generate_response(self, question: str) -> str:
        pass

    @abstractmethod
    def get_service_name(self) -> str:
        pass

    @abstractmethod
    def format_result(self, query: str, result: str) -> str:
        service_name = self.get_service_name()
        markdown_result = f"""##Service : {service_name} 
                              **Query** : {query}
                              **Result** : {result} """
        return markdown_result 


