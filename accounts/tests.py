from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
# Create your tests here.


class TestForm(TestCase):
    
    User = get_user_model()
    
    def test_url_exists_at_correct_location_signup(self):
        
        response = self.client.get("/accounts/signup/")    
        self.assertEqual(response.status_code, 200)
    
    def test_name_template_signup(self):
        
        response = self.client.get(reverse("signup"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "registration/signup.html")

    def test_signup_form(self):
        
        response = self.client.post(reverse("signup"),
            {
                "username": "testuser",
                "email": "testuser@gmail.com",
                "password1": "Pass123@",
                "password2": "Pass123@",
            },)
        
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.User.objects.all().count(), 1)
        self.assertEqual(self.User.objects.all()[0].username, "testuser")
        self.assertEqual(self.User.objects.all()[0].email, "testuser@gmail.com")
        
######################################################################################################################
    
    def test_url_exists_at_correct_location_change_info(self):
        
        # create user object
        self.user = self.User.objects.create_user(username="mazen", password="Mazenmezo2003@")
        
        # log the user in
        self.client.login(username="mazen", password="Mazenmezo2003@")
        
        response1 = self.client.get("/accounts/change-info/")
        
        self.assertEqual(response1.status_code, 200)
        
    def test_name_template_change_info(self):
        
        # create user object
        self.user = self.User.objects.create_user(username="mazen", password="Mazenmezo2003@")
        
        # log the user in
        self.client.login(username="mazen", password="Mazenmezo2003@")
        
        response = self.client.get(reverse("change-info"))
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "registration/change_info.html")
        
    def test_change_info_form(self):
        
        # create user object
        self.user = self.User.objects.create_user(
            username="mazen", password="Mazenmezo2003@", phone="01151170355", age=20, email="waleedmazen58@gmail.com",
        )
        
        # log the user in
        self.client.login(username="mazen", password="Mazenmezo2003@")

        # send post request of changing the user info
        response = self.client.post(reverse("change-info"),
            {
                "username": "mazn",
                "phone": "01095863995",
                "age" : 22,
                "email": "waleedmazen85@gmail.com"
            },)
        
        # test redirect assertion
        self.assertEqual(response.status_code, 302)
        
        # refresh db to reflect changed info to db 
        self.user.refresh_from_db()
        
        # test the updated user info 
        self.assertEqual(self.user.username, "mazn")
        self.assertEqual(self.user.phone, "01095863995")
        self.assertEqual(self.user.age, 22)
        self.assertEqual(self.user.email, "waleedmazen85@gmail.com")