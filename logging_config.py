# Import the logging module, which provides a flexible way to log events in your application
import logging

# Configure the basic logging settings:
#   - filename: specify the file where log messages will be written ('app.log' in this case)
#   - level: set the minimum log level to DEBUG, which means all messages with level DEBUG or higher will be logged
logging.basicConfig(filename='app.log', level=logging.INFO)

# Create a logger object with the name of the current module (__name__).
# This allows you to control the logging behavior for this specific module independently of other modules.
logger = logging.getLogger(__name__)

# INFO
# WARNING
# ERROR
# CRITICAL
# DEBUG
