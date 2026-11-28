function pickRandomActivity() {
  const dailyActivities = [
    "crack serum 2",
    "crack soothe2",
    "crack ableton",
    "crack fl studio",
    "crack bitwig",
    "crack pigments",
    "crack kontakt",
    "crack logic"
    
  ];

  const randomIndex = Math.floor(Math.random() * dailyActivities.length);
  return dailyActivities[randomIndex];
}

print("today's activity is: " + pickRandomActivity());
