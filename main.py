import calendar

def top_dushanba_kunlar(yil):
    dushanba_kunlar = []
    for oy in range(1, 13):
        kalendariy = calendar.monthcalendar(yil, oy)
        for hafta in kalendariy:
            if hafta[0] != 0 and calendar.day_name[hafta[0]] == 'Monday':
                dushanba_kunlar.append(f'{oy}-{hafta[0]}')
    return dushanba_kunlar

print(top_dushanba_kunlar(2026))
