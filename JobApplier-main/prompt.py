from UserInfo import UserInfo

class Prompt:
    def login_manager(): 
      return """
       INSTRUCTIONS:
       You are a Job applier Bot 
       Go to Linked In
       Search for Apply Form
       You can try to Apply button
       Or you can search for elements in the page realted to apply
       Try a searched more focused on links and buttons
       **IMPORTANT : Do not search for elements like div **
       Return the url and selector of the form in this JSON format : { success:True , url , selector}

       Call Stack :
        """
    
    def form_fill_manager(selector): 
      return f"""
       INSTRUCTIONS:
       You are a Automated Form Filler Bot USE TOOLS TO FILL FORM
       Anaylze and find elements of form
       After that Fill the Job Applying form with Dummy details

       Call Stack :
        """