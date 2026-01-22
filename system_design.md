# High level System Design Document

## Problem definition and goals
Currently, popular navigation apps such as Google Maps or Apple Maps provide users in Australian cities with directions based on shortest distance and estimated travel time. Large Australian cities like Sydney and Brisbane have many toll roads that do save drivers time but can be expensive. While these navigation apps do provide the option for drivers to avoid toll roads, they don't allow drivers to optimize their routes based on the balance between time savings and cost of tolls. The goal of this system is to allow drivers to choose the toll roads that cross the route they are taking based on their own preferences for time vs cost.

For example, in Sydney, A driver may want to drive from North Sydney to Hurstville. The quickest route would be take both the harbour bridge and the M5 East tunnel, which would cost the driver $12.80 in tolls and take 33 minutes. However, the driver may prefer to take a route that only uses the harbour bridge but avoids the M5 East tunnel would take slightly longer but would save $8.40 and the time gained travelling through the M5 East tunnel may not be worth the extra cost. However, not taking any toll roads would mean diverting around the harbour bridge and taking a much longer route that could take over an hour. The goal of this system therefore is to provide drivers with the optimal route based on their own preferences for time vs cost of tolls. Initially this project will be based in Sydney, with the goal of expanding to other Australian cities in the future.

### Primary users
The primary users of this system will be drivers in Australian cities who want to optimize their routes based on a balance between travel time and toll costs. This includes daily commuters, occasional drivers, and delivery drivers who frequently navigate through toll roads. The system will cater to users who are cost-conscious and want to make informed decisions about their routes based on their personal preferences for time savings versus toll expenses.

### Core use cases
1. **Route Optimization**: Users can input their starting point, destination, and preferences (e.g., avoid tolls, minimize travel time) to receive an optimized route that balances time and cost.
2. **Cost Estimation**: The system provides users with an estimate of toll costs for different route options, helping them make informed decisions.
3. **Historical Data Analysis**: The system can analyze historical traffic and toll data to suggest the best routes based on time of day and user preferences.
4. **User Feedback Loop**: Users can provide feedback on their route choices, allowing the system to learn and improve its recommendations over time.

### General success criteria

A system that takes an input of a starting location, destination, and user preferences (e.g., avoid tolls, minimize travel time) and outputs an optimized route that balances travel time and toll costs. The system should be able to provide multiple route options with estimated travel times and toll costs for each option. The system should also be able to learn from user feedback and historical data to improve its recommendations over time. Initially, the system will not consider real time traffic data, nor will it have a refined UI. Intially, users are given a command line interface to input their data, and the output will be the optimal GPX file for their route.

## Functional requirements and non-functional requirements

### Functional requirements

#### User inputs
1. The system shall allow users to input a starting location and destination.
2. The system shall show all available toll roads along the route and include the fastest route without tolls.
3. The system shall allow users to specify their preferences for route optimization (e.g., minimize travel time, minimize toll costs, balance time and cost).
4. The system shall allow users to input their vehicle type to accurately calculate toll costs (Class A or Class B).

#### Outputs
1. The system shall provide users with a route based on their input preferences and whether they would like to avoid specific toll roads along their route.
2. The system shall provide estimated travel time and toll costs for the suggested route.

#### Core actions
1. The system shall calculate the optimal route based on user preferences and input locations.
2. The system shall retrieve toll cost data for the specified route and vehicle class.
3. The system shall generate a GPX file for the suggested route that can be used in navigation apps.

### Non-functional requirements
1. **Performance**: The system should provide route suggestions within 5 seconds of user input.
2. **Scalability**: The system should be designed to handle an increasing number of users and expand to other Australian cities in the future.
3. **Availability**: The system should be available 24/7 and be available to while offline (with cached data).
4. **Usability**: The system should have a user-friendly interface that is easy to navigate, even in its initial command line form.
5. **Maintainability**: The system should be designed in a modular way to allow for easy updates and maintenance, especially as new toll roads are built or toll costs change.
6. **Reliability**: The system can provide suggestions based on historical traffic data but this will be limited as traffic data will not be real-time, users are advised to check for live traffic updates before starting their journey.
7. **Security**: The system should ensure that user data is protected and not shared with third parties without consent.

## Assumptions and constraints
1. The system will initially focus on Sydney, Australia, with plans to expand to other Australian cities in the future.
2. The system will not consider real-time traffic data in its initial version, relying instead on historical traffic patterns.
3. The system will not have a refined user interface in its initial version, focusing instead on core functionality.
4. The system will require access to up-to-date toll cost data for accurate calculations.
5. The system will assume that users have access to a device capable of running the application and viewing GPX files.
6. The system will account for dynamic changes in Sydney Harbour bridge and tunnel toll prices based on time of day. This is relatively simple as there are only three time periods (peak, off-peak and super off-peak) for these tolls.

7. Rerouting and real time updates are based upon the third party navigation app used to open the GPX file, and are outside the scope of this system for now.
8. The system will not account for other factors that may influence route choice, such as scenic routes or personal preferences beyond time and cost, fuel efficiency is generally not considered as the goal of the system to reroute users around specific toll roads. the system will generally attempt to avoid circuitous routes or residential streets.
9. In the event that a toll road is unavoidable the system will inform the user that the toll road is unavoidable and provide the best possible route given that constraint.

### Core components
Description of the core components of the system by breaking it into logical parts.
1. **User Interface (UI)**: A command-line interface that allows users to input their starting location, destination, vehicle type, and route preferences.
2. **Route Optimization Engine**: The core component that calculates the optimal route based on user inputs, historical traffic data, and toll costs.
3. **Toll Cost Database**: A database that stores up-to-date toll cost information for various toll roads in Sydney, categorized by vehicle type. We can use a simple relational database for this and a python based SQL library to interact with it.
4. **GPX File Generator**: A module that generates GPX files for the suggested routes, which can be used in navigation apps. There is probably a python library/API for this.
5. **I/O System**: The component responsible for handling input and output operations, including reading user inputs, writing logs, and generating output files. This project is built to be used offline so map data is saved to disk and read from there as needed.
6. **Data Storage**: A storage system for historical traffic data, toll road information and favorite routes. This could be a combination of relational databases and file storage for map data.



#### Key entities (tables, collections, schemas)

1. **Users**: Stores user information, including preferences and favorite routes.
   - user_id (PK)
   - name
   - email
   - vehicle_type
   - favorite_routes (FK)

2. **Routes**: Stores information about calculated routes.
   - route_id (PK)
   - user_id (FK)
   - start_location
   - end_location
   - distance
   - average_speed_limit (rounded to nearest 10 km/h)
   - estimated_time
   - toll_cost

3. **TollCosts**: Stores toll cost information for various toll roads.
   - toll_id (PK)
   - toll_road_ref (FK)
   - road_name
   - vehicle_type

   For Harbour Bridge and Tunnel, we need to store dynamic pricing based on time of day:
   - peak_cost
   - off_peak_cost
   - super_off_peak_cost

4. **TrafficData**: Stores historical traffic data for route optimization.
   - road_id (PK)
   - road_name
   - timestamp
   - traffic_conditions (e.g., None, light, moderate, heavy)
   - time_penalty_factor (for traffic conditions)

5. **GPXFiles**: Stores generated GPX files for routes.
   - gpx_id (PK)
   - route_id (FK)
   - file_path

#### Relationships between entities
1. **Users to Routes**: One-to-Many relationship (one user can have multiple routes).
2. **Routes to TollCosts**: Many-to-Many relationship (a route can include multiple toll roads, and a toll road can be part of multiple routes).
3. **Routes to GPXFiles**: One-to-One relationship (each route has one associated GPX file).
4. **Roads to TrafficData**: One-to-Three relationship (each toll road can have one of three traffic conditions).
5. **TrafficData to time of day**: Many-to-One relationship (multiple traffic data entries can correspond to a single time of day category).


#### Indexing strategy
1. **Users Table**: Index on `user_id` for quick lookups of user information.
2. **Routes Table**: Index on `route_id` for quick lookups of route information.
3. **TollCosts Table**: Index on `toll_id` for quick lookups of toll cost information.
4. **TrafficData Table**: Index on `road_id` for quick lookups of traffic data.

#### Read and write patterns
1. **Read Patterns**:
   - Frequent reads from the `TollCosts` table to retrieve toll cost information during route optimization.
   - Frequent reads from the `TrafficData` table to assess historical traffic conditions for route calculations.
   - Reads from the `Routes` table when users request their saved routes or when generating GPX files.

2. **Write Patterns**:
   - Writes to the `Routes` table when users create new routes based on their inputs.
   - Writes to the `GPXFiles` table when new GPX files are generated for suggested routes.
   - Occasional writes to the `TrafficData` table when updating historical traffic data

### API design and interfaces

#### Key endpoints
1. **POST /optimize-route**
   - Description: Accepts user inputs (start location, destination, vehicle type, preferences) and returns an optimized route with estimated travel time and toll costs.
   - Request Body:
    ```yaml
    start_location: "string"
    Response Body:
    ```yaml
    optimized_route:
        route_id: string
        start_location: string
        end_location: string
        distance: float
        estimated_time: float
        available_toll_roads:
            - toll_road_ref: string
              road_name: string
        total_toll_cost: float
    ```

    Response Body:
    ```yaml
    optimized_route:
        route_id: string
        start_location: string
        end_location: string
        distance: float
        estimated_time: float
        available_toll_roads:
            - toll_road_ref: string
              road_name: string
              max_cost: float
        total_toll_cost: float
    ```
    

2. **POST /further-optimize-route**
   - Description: Accepts an existing route ID and additional user preferences to further optimize the route.
   - Request Body:
    ```yaml
    route_id: "string"
    additional_preferences:
        minimize_time: false  # boolean
        avoid_identified_tolls:     # dictionary
            toll_road_ref: string
            road_name: string
        
    ``` 
    - Response Body:
    ```yaml
    optimized_route:
        route_id: string
        start_location: string
        end_location: string
        distance: number
        estimated_time: number
        available_toll_roads:
            - toll_road_ref: string
              road_name: string
        toll_cost: number
    ```
2. **GET /toll-costs**
   - Description: Retrieves toll cost information for specified toll roads based on vehicle type from the TollCosts table.
   - Query Parameters:
    ```yaml
    toll_road_ref: "string"
    vehicle_type: "string"
    time_of_day: "string"  # e.g., peak, off-peak, super off-peak, only relevant for Harbour Bridge and Tunnel
    ```
    - Response Body:
     ```yaml
     toll_costs:
         - toll_road_ref: string
           road_name: string
           vehicle_type: string
           cost: float
     ```

3. **GET /traffic-data**
   - Description: Retrieves historical traffic data for specified roads to assist in route optimization.
   - Query Parameters:
    ```yaml
    road_id: "string"
    time_of_day: "string"  # e.g., peak, off-peak, super off-peak
    ```

   - Response Body:
    ```yaml
    traffic_data:
        - road_id: string
          time_of_day: string
          average_speed: float
          congestion_level: string
    ```

#### Versioning strategy
1. **Versioning**: The API will use semantic versioning (e.g., v1.0.0) to manage changes and updates. Major changes that break backward compatibility will increment the major version number, while minor changes and patches will increment the minor and patch version numbers, respectively.
2. **Deprecation Policy**: Older versions of the API will be supported for a defined period (e.g., 6 months) after a new major version is released, allowing users time to transition to the latest version.


### Core algorithms and logic flow

1. **Route Optimization Algorithm**:
   - Input: Starting location, destination, vehicle type, user preferences.
   - Process:
     - Retrieve all possible routes between the starting location and destination using a mapping API or preloaded map data.
     - For each route, calculate the total distance, estimated travel time (using historical traffic data), and total toll costs (using the TollCosts database).
     - Apply user preferences to filter and rank routes based on criteria such as minimizing travel time, minimizing toll costs, or balancing both.
   - Output: A ranked list of optimized routes with details (distance, estimated time, toll costs).

2. **Toll Cost Calculation**:
   - Input: Route details, vehicle type, time of day (for dynamic tolls).
   - Process:
     - For each toll road on the route, retrieve the toll cost from the TollCosts database based on the vehicle type and time of day.
     - Sum the toll costs for all toll roads on the route.
   - Output: Total toll cost for the route.

3. **Scoring and weighting Mechanism**:
   - Input: Route details, user preferences.
   - Process:
     - Assign weights to travel time and toll costs based on user preferences (e.g., 70% weight to travel time, 30% weight to toll costs).
     - Calculate a composite score for each route using the formula:
       ```
       composite_score = (weight_time * normalized_travel_time) + (weight_cost * normalized_toll_cost)
       ```
     - Normalize travel time and toll costs to a common scale (e.g., 0 to 1) for fair comparison.
     - Assign weights to travel time based on historical traffic data (e.g., higher weight during peak hours).
     - Traffic condition categories and subsequent weightings (expressed as percentage reduction in average speed):
        | Traffic condition | Speed reduction penalty (average) | Typical time-of-day windows (Sydney) |
        |---|---:|---|
        | None | 0% | Super off-peak: 22:00–05:59 |
        | Light | 10% | Off-peak: 10:00–14:29, 19:00–21:59 |
        | Moderate | 25% | Shoulder periods: 06:00–06:59, 09:00–09:59, 14:30–16:00, 18:00–18:59 |
        | Heavy | 50% | Peak: 07:00–08:59, 16:00–17:59 |

   - Output: Composite score for each route, used for ranking.

#### Caching strategy
1. **Route Caching**: Frequently requested routes can be cached to reduce computation time for subsequent requests. The cache can store the optimized route details along with a timestamp to ensure freshness. Favourite routes saved by users can also be cached for quick access.
2. **Toll Costs Caching**: No need to frequently update toll costs as they change infrequently. Toll cost don't need to be cached because they are stored in a database that can be queried quickly.
3. **Traffic Data Caching**: Historical traffic data can be cached to speed up route calculations on major state owned roads. However, since this data is not real-time, it can be updated periodically (e.g. monthly) to ensure accuracy.

#### Fallback logic
1. **Route Calculation Fallback**: If the route optimization engine fails to calculate an optimized route (e.g., due to data unavailability), the system should fall back to providing the shortest distance route with and without tolls.

### Scalability and performance considerations

Not decided yet. Will add stuff here after initial implementation.