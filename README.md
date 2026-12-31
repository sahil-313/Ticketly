# Ticketly

## Overview
The name of the project is "Ticketly". Ticketly is a web application that allows users to create and purchase tickets for events. It features user authentication, event creation, the ability to purchase tickets for events, automatic ticket generation, a search functionality, and a dynamic carousel displaying random events.

## Distinctiveness and Complexity
Ticketly is a unique project that incorporates user authentication, event management, search functionality, wallet-based transactions, automatic ticket generation (in the form of pdf) and dynamic content rendering. The complexity is evident in the integration of various Django features, JavaScript for dynamic content, media file handling such as images, pdf's and handling of user data securely.

### Distinctiveness
- **Event Creation**: Allows users to create events with the option to create events of different types such as Physical Events (events that are hosted at a venue) and Online Events (events that are hosted on an online streaming platform).
- **Wallet Transactions**: Includes an inbuilt digital wallet system for purchasing tickets, adding an extra layer of complexity with balance checks and transaction management.
- **Ticket Generation**: Generates a pdf format of the ticket upon successful purchase of an event's ticket by the user.

### Complexity
- **User Authentication**: Implements secure user authentication to ensure that only registered users can perform certain actions such as create events and purchase tickets.
- **Dynamic Content**: Utilizes JavaScript to dynamically display different content such as search results and carousel content.
- **Responsive Design**: Ensures the application is mobile-friendly and visually appealing across different devices.
- **Database Integration**: Manages event, user, interest's, wallet, and ticket data using Django’s ORM.
- **Media File Handling**: Securely stores and handles different types of media files such as images for user's profile pictures and event thumbnails and pdf's for event tickets in a file system.

## File Structure
- **README.md**: This file, providing an overview of the project, its distinctiveness, complexity, and how to run it.
- **requirements.txt**: Lists all Python packages required to run the application.
- **settings.py**: Configures Django settings, including database connections, installed apps and route for media files.
- **urls.py**: Defines the URL routing for the application.
- **views.py**: Contains the view functions for handling application requests and providing the suitable response.
- **models.py**: Defines the database models for interests, events, users, wallets, and tickets.
- **utils.py**: Includes helper functions that are used by the views in views.py.
- **templates/**: Contains HTML templates for rendering the frontend pages.
- **static/**: Includes all sorts of static files such as CSS, JavaScript, Images and PDF's required for the proper working of the app.

## How to Run the Application
1. **Clone the Repository**: Clone the project repository to your local machine using `git clone <repository-url>`.
2. **Navigate to Project Directory**: `cd ticketly`
3. **Install Dependencies**: Install the required Python packages using `pip install -r requirements.txt`.
4. **Run Migrations**: Apply database migrations with `python manage.py migrate`.
5. **Run the Development Server**: Start the Django development server with `python manage.py runserver`.
6. **Access the Application**: Open your web browser and navigate to `http://localhost:8000/`.

## Additional Information
- Ensure you have Python and Django installed on your system.

## Dependencies
Ensure all dependencies are listed in the `requirements.txt` file. Here are some of the key dependencies:
- Django
- thefuzz[speedup]
- reportlab
