from ._anvil_designer import RegisterFormTemplate
from anvil import *
from anvil.js import get_dom_node

class RegisterForm(RegisterFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)


  def register_click(self, **event_args):
    root = get_dom_node(self)

    username_box = root.querySelector('[anvil-name="username_box"]')
    email_box = root.querySelector('[anvil-name="email_box"]')
    password_box = root.querySelector('[anvil-name="password_box"]')
    confirm_box = root.querySelector('[anvil-name="confirm_box"]')

    username = username_box.value if username_box else ""
    email = email_box.value if email_box else ""
    password = password_box.value if password_box else ""
    confirm = confirm_box.value if confirm_box else ""


    if not username or not email or not password:
      alert("Täytä kaikki kentät")
      return

    if password != confirm:
      alert("Salasanat eivät täsmää")
      return


    alert(f"Tili luotu: {username}")

    open_form("LoginForm")

  def back_click(self, **event_args):
    open_form("LoginForm")