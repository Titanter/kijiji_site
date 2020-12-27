# kijiji_site
Hello, to test the app locally the only thing that should be changed is the password to the postgres database in the settings.py file,
found inside the kijiji_site folder.
And then to import the database using the csv file of the database.


State of the project:
--
Work done by Justin:

-The logging (forms), signing in and signing up, is currently accessible. 
-The app allows you to update your profile picture and update you password.
-profile displays user information
-The chat allows you to communicate with users with their username. Blog is incomplete so, the plan was to have a link under every item to chat with
another user, sending the username to the chat lobby.
-The chat saves messages between users and retrieves newly sent ones, to simulate real time messaging.
Alex:
-Each individual item in the Blog redirects to a private chatroom with the item's owner.