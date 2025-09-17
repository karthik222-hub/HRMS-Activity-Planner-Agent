from datetime import datetime, timedelta
from src.logger import logger

class Scheduler:
    def __init__(self, controller):
        self.controller = controller
        
    def schedule_planning_run(self, input_data: dict):
        """Schedule a planning run"""
        logger.info(f"Scheduling planning run for {datetime.now()}")
        return self.controller.process_request(input_data)
        
    def handle_webhook(self, webhook_data: dict):
        """Handle incoming webhook for planning requests"""
        logger.info("Processing webhook request")
        return self.controller.process_request(webhook_data)