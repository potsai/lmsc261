const activities = ["babysit tadpoles", "flies for lunch", "tongue stretch", "swimming lesson"];

let userActivity = prompt("pick an activity number from 1 to 4:");

if (userActivity == 1) {
  print(activities[0]);
} else if (userActivity == 2) {
  print(activities[1]);
} else if (userActivity == 3) {
  print(activities[2]);
} else if (userActivity == 4) {
  print(activities[3]);
} else {
  print("pick a number from 1 to 4!");
}