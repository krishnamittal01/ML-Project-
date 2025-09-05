import sys 
import os
import logging




def error_message_deatil(error,error_detail:sys):
    _,_,exc_tb=error_detail.exc_info()
    file_name=exc_tb.tb_frame.f_code.co_filename
    line_numnber=exc_tb.tb_lineno
    error_message="Error occured in python script name [{0}] line number [{1}] error meassage [{2}]".format(
        file_name,line_numnber,str(error)
    )
    return error_message
class CustomException(Exception):
    def __int__(self,error_message,error_details:sys):
      super().__init__(error_message)
      self.error_message=error_message_deatil(error_message,error_detail=error_details)
    def __str__(self):
        return self.error_message
    