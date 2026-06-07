# Alarm Clock CLI

## Overview

A command-line alarm clock application built using Python.

## Features

- Set alarms using HH:MM:SS format
- View active alarms
- Multiple alarm support
- Input validation
- Real-time monitoring using background threads

## Technologies Used

- Python
- datetime
- threading
- time

## Design Decisions

I chose a CLI-based design to keep the application lightweight and focused on core functionality.

A background thread continuously monitors alarm times while the main thread remains available for user interaction.

## How to Run

```bash
python alarm.py
```

## Example

1. Set Alarm
2. View Alarms
3. Exit

## Testing

- Tested valid alarm inputs
- Tested invalid formats
- Tested multiple alarms
- Verified alarm triggering at scheduled times