import PySimpleGUI as sg
from countdown import countdown as cd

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
	sg.popup_notify('Timer Set')
	cd((hours_time*60)+mins_time,secs_time)
	sg.popup_auto_close('Timer Has Finished')
	
	