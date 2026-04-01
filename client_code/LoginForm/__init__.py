from ._anvil_designer import LoginFormTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
from anvil.js import get_dom_node


class LoginForm(LoginFormTemplate):
  def __init__(self, **properties):

    self.init_components(**properties)
    
    root = get_dom_node(self)

    self.login_btn = root.querySelector('[anvil-name="login_btn"]')
    self.register_btn = root.querySelector('[anvil-name="register_btn"]')
    self.forgot_link = root.querySelector('[anvil-name="forgot_link"]')


    self.login_btn.addEventListener("click", self.login_click)
    self.register_btn.addEventListener("click", self.register_click)
    self.forgot_link.addEventListener("click", self.forgot_click)

  def login_click(self, event):
    open_form("MainForm")

  def register_click(self, event):
    open_form("RegisterForm")

  def forgot_click(self, event):
    open_form("ForgotPasswordForm")
