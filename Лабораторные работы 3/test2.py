def find_common_participants(participants_first_group, participants_second_group, div_ = ","):

    return sorted(set(participants_first_group.split(div_)).intersection(set(participants_second_group.split(div_))))

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print(f"Common participants: {find_common_participants(participants_first_group, participants_second_group, "|" )}")

