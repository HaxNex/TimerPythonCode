import PySimpleGUI as sg
import time

sg.theme("TanBlue")
min_secs_num = list(range(0,60))
hours_nums = list((range(0,24)))
hours_list = list()
min_secs_list = list()
timer_set = False
for i in hours_nums: hours_list.append("{:02d}".format(hours_nums[i]))
for i in min_secs_num: min_secs_list.append("{:02d}".format(min_secs_num[i]))

layout = [
        [sg.Text('Hours'),sg.Sizer(20,1),sg.Text('Minutes'),
        sg.Sizer(18,1),sg.Text('Seconds')],

        [sg.Spin(hours_list,size=(2,1),key='-HOUR-LIST-BOX-',enable_events=True,readonly=True,initial_value=hours_list[0]),
        sg.Push(),
        sg.Spin(min_secs_list,size=(2,1),key='-MINS-LIST-BOX-',enable_events=True,readonly=True,initial_value=min_secs_list[0]),
        sg.Push(),
        sg.Spin(min_secs_list,size=(2,1),key='-SECS-LIST-BOX-',enable_events=True,readonly=True,initial_value=min_secs_list[0])],
        
        [sg.Exit('Set CountDown Timer')]        
        ]



window = sg.Window('Countdown Timer',layout,element_justification='c')

while True:
	event, values = window.read()
	if event == sg.WINDOW_CLOSED:
		break
	elif event == 'Set CountDown Timer':
		timer_set = True
		break
		

window.close()
if timer_set:
	hours_time = int(values.get('-HOUR-LIST-BOX-'))
	mins_time = int(values.get('-MINS-LIST-BOX-'))
	secs_time = int(values.get('-SECS-LIST-BOX-'))
	t = (hours_time*3600) + (mins_time*60) + secs_time
	sg.popup_notify('Timer Set')
	window2 = sg.Window('Time',[[sg.Text('Timer Set',key='-TIME-TEXT-')]],no_titlebar=True,location=(1450,800))
	while True:
		
		event, values = window2.read(timeout=0)
		if event == sg.WINDOW_CLOSED:
			break

		if t <= 0:
			break

		while t:
			mins, secs = divmod(t, 60)
			t -= 1
			timer = '{:02d}:{:02d}'.format(mins, secs)
			#print(timer)
			window2['-TIME-TEXT-'].update(timer)
			window2.read(timeout=0)
			time.sleep(1)
	window2.close()
	sg.popup_auto_close('Timer Has Finished')