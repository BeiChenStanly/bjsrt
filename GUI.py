from os import path, remove
from SubtitleExtractor import SubtitleExtractor
from tkinter import Tk, Label, Button, Entry, filedialog, messagebox
from os.path import exists
from base64 import b64decode
class SubtitleExtractorGUI:
    def __init__(self, master: Tk):
        self.master = master
        master.title("必剪字幕提取器")

        self.label = Label(master, text="必剪字幕提取器", font=("Arial", 16))
        self.label.pack(pady=10)

        self.input_label = Label(master, text="必剪工程文件.bjson文件：")
        self.input_label.pack()
        self.input_entry = Entry(master, width=50)
        self.input_entry.pack(pady=5)
        self.input_button = Button(master, text="浏览", command=self.browse_input)
        self.input_button.pack()

        self.output_label = Label(master, text="输出SRT文件路径：")
        self.output_label.pack()
        self.output_entry = Entry(master, width=50)
        self.output_entry.pack(pady=5)
        self.output_button = Button(master, text="浏览", command=self.browse_output)
        self.output_button.pack()

        self.output_filename_label = Label(master, text="输出文件名：")
        self.output_filename_label.pack()
        self.output_filename_entry = Entry(master, width=50)
        self.output_filename_entry.pack(pady=5)
        self.output_filename_entry.insert(0, "output.srt")

        self.extract_button = Button(master, text="提取", command=self.extract_subtitles)
        self.extract_button.pack(pady=20)

        self.status_label = Label(master, text="", fg="green")
        self.status_label.pack()

        self.help_button = Button(master, text="帮助", command=self.open_help)
        self.help_button.pack(side="left", padx=10, pady=10)

        self.github_button = Button(master, text="GitHub", command=self.open_github)
        self.github_button.pack(side="right", padx=10, pady=10)

    def browse_input(self):
        file_path = filedialog.askopenfilename(filetypes=[("BJSON files", "*.bjson"), ("All files", "*.*")])
        if file_path:
            self.input_entry.delete(0, 'end')
            self.input_entry.insert(0, file_path)

    def browse_output(self):
        file_path = filedialog.askdirectory()
        if file_path:
            self.output_entry.delete(0, 'end')
            self.output_entry.insert(0, file_path)

    def extract_subtitles(self):
        input_path = self.input_entry.get()
        output_path = self.output_entry.get()
        output_filename = self.output_filename_entry.get().strip()

        if not input_path or not output_path or not output_filename:
            messagebox.showerror("错误", "请指定输入输出")
            return

        if not exists(input_path):
            messagebox.showerror("错误", "输入文件不存在！")
            return
        try:
            subtitles = []
            extractor = SubtitleExtractor(subtitles)
            extractor.extract(input_path, path.join(output_path, output_filename))
            self.status_label.config(text="成功生成SRT文件", fg="green")
        except Exception as e:
            messagebox.showerror("错误", f"出现错误：{e}")
            self.status_label.config(text="生成SRT失败", fg="red")
    
    def open_help(self):
        messagebox.showinfo("帮助", """
使用说明：
1. 在“必剪工程文件.bjson文件”字段中选择必剪的.bjson文件。
2. 在“输出SRT文件路径”字段中选择输出SRT文件的目录。
3. 点击“提取”按钮开始提取字幕。
                            """)

    def open_github(self):
        url='https://github.com/beichenstanly/bjsrt'
        import webbrowser
        webbrowser.open(url)

if __name__ == "__main__":
    img=b'AAABAAEAAAAAAAEAIAC0FQAAFgAAAIlQTkcNChoKAAAADUlIRFIAAAEAAAABAAgGAAAAXHKoZgAAAAFvck5UAc+id5oAABVuSURBVHja7Z0NkF1FlccPxIQoSeapgVVwAcWNYZePYJSsRCGgoMCKCQuSQoMilAXlwqoEYRcLcBUSSDITgviBJCqoiAhkAVF35SNYWn6sYFRwibVg/ApggIiQZAIhew7dD2YmM5P33ty+3X3v71f1r0pl3sy793b37dPnnD4tAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAHVje9Vor+15HADVZ6xqimqOap5qmdc8/39T/GcAoGKz/XTVUtWDqs2qLQO02f9sqf8sVgFABRinmqtaPcigH0qr/e+M4/EB5Mt41XzV+jYGf1P2OxeruniMAHma/XM7HPxN9aq6eQkA5Mf0Ns3+obRRtUj1Uh4pQB6YJ//KAgZ/U5tUPaoJPFqA9NlPnEd/S4HCEgDIBIvpby74BdC0BBZhCQCkizn/5gcY/H0tAXMMNnjUAOnxInHJPFsCqtdbArwEAGr4Ami+BMwxSIgQoEZLACwBgMQJ5QQkWQggA0KEAQkRAmRC0YlArYYIzRIgRAiQAEWlArejDfgEANKgiM1AnVoCC7EEAOJj24EXiHPUlfkSaCYL4RgEiEyXH4wbS34J9HpLgJcAQGQm+MG4KcJLAMcgQAI0xDnoyrYENvqXT4MmgDbZWbWv6kjVCapjVNNUu6nG8Hg6swQWRbAE2EUI7TBJdY7qdtVaP4ls8hblX1UrVUtUh4graw+ZWAKECGE4dlSd7Ad4K5msa3yf2p1H15klsAFLABLqkxf5Gb7dfnWrai8eYXuYd/6rJb8AsARgOKt0JBPSrd43AC2yp19jbYkgQoTQdyJaKMXkqnTjE2j9oX8p0uBnFyH07YfdUlyimvkEZvBYh8cKhpwVYf0/nCXAcqCeZv9CKT5L1aIDhAiH4VDVHxIY/OwirC9NJ3SIFPWV+AKGxhIrvpPQ4McxWM+ZP2QY2qII03jMW7Od6kwpf2MQIUIYOPOHTESz/j2LR701llK5KtHBjyXAzF/kRDKbx90fc/wtTnzwU0+g2jN/WZvR7AVzJI+8P2+S8qsDUU8ARMrfjr7WW7vgscSInowGP8lC1Rr8IUJ9w+kOcc5u8Owt5VYIpp4ANM3+7pIHv20gOodH359zVc9k+gKgnkC+Dr+FUv6OU8sBmMTjf4G/Ud2V8eAnRJjnzB+j5sST4rYSQx/MG/qXCrwACBHmM/PHqjUxT1w9AfCMUl0ceFZ+GksAIs/8vfSJwXm56qcBB+L8SOs8LAFmfjaTtYCdDLQ20IO/TfUKcecOLIzU8NbhCBGmMfPHOHuC7eTb4KOBzLHHxVVnbRIj1ksHSAPOnEh4/b800MP/Tz/zDzQBrUE2SBxLABMwjtm/INISsJs2Hx4zz+8MNOBmD2MKYgnUg/ESbj8/TuAC2Ef1fwEa4G4ZvgRzLEug6Rh8KU1fysxPGyfOwaqnAjTCpX55sa3ZIcYxZFQWKsfhF8PKo23bxMz0ZwtuBHuhnNjmLFH2+nADs0TQmZ8DZTLhXwM0xO9VU9ucLWKuE/EJ5D/z49/pgO1VnwrQGPeqJrZ5LdZwMWLENmv0MGsUQpfES/Jh5u8AW6MvCdAgK1RjO+xAC+lA2Q7+WC9wQn0dYuW/rgjQKDdK5/XWMSHzNPtZwmX6AlgWoGG+LiM7cKHpGCR8lIfDL+Y+D9oqQQvgOhn5iSuECHH4keRTwgvg8gAN9F+qHQqaXWKmkDK7YKVVGosCzA/QSPcU+HaOPcuwvhy6TbDOKsDHAjSUFRadXOA1xtpFiId58Jl/kcTZzMV+/gC8P0Bj2TbgmQVfZ+wQIZYA+/kryeGBTLn/CHCt1BOIB/v5K4ql7P4pQMN9T7VTQBOUklLlO/xiLMFI0AqMbdn9cYDGswrDhwY0RSkqWZ7Zz37+CvNi1bWBGvGz4o4bC+mMYsdZeIcfz7jiXCDFbwk22SGj00qYnWKEo6o+O/Fsa8Q/qdYFalCrNxjyEIbm+pRZqhozP6G+CLxKdX+gRjVfwOwSZquyD5dszlYLKzZbxUry4XDXiFja7rKAjftz1X6B7yF2slAVwlSE+mrMewO/9W9W7UoHTnrw8wKtMX8n7sjkkOexXy2uDDkmbHpmP0uommMbgy4L3OB2QOjXVHuU5MRajxMLJyq0jpUIfzRww1u40bIEDyzBpL225E6dWxiLUB/0w4pwXFdSJ/iN6gzVzgHuwwqSnua/Y0sE5TC7Na0kZn7ox0xxu/nKWjd/W3VsQU4gm1FmqW6J0LFzmuVIpYZhrYAbSu4Ylivw36pTxYULx7VxvZZktK/qg6rvSriEpqrMdrFmfvbzZ8TbS/AFDBUpsHMK7VThC1VzVAep/t47Dl+t2kv1FtV7xJ1psNyb+psTGviphgjZTg0tYRuELk9g8Kz3y5FHVA952b8fE3f82LOJDvoUB0AzR6JXyJGAFthb9ctMBlguL4FYxSybh3bEKq6K2Z8pJ0uYk4PrqhhFLSmqCiPqPF/IyNTOQWU6Bs1BOk8I9cEI2FP1AwZuliFCs+CeFMKfMEIO9d55Bm8+s+QkCbu3g/38NWI7cbsFH2XgZrMZ5hwpNzTKfv6KY7X9LHV3HQM3eU+5pVffIeVHOHD4VZyxqrNVf2XgJj2ALDNyrRDqgwBYktCZ4pJxGLxpJgsdWZLnH4dfTbESYrbb7qEKD8gnJN+DMGZL+I0+nNJbc0apjlH9uoKDf5W4MxN7JM8DMWYFvm5mfnieA8Rtv32mAgPfvOa3iduAJH4mjplC2+nsOi2gn4aZH7ZiF9V8cRt1ch38tulosbgS6X3JMZV2N9UvAl0ToT4YlDHe+bRCXO2/XAa+WS4/VB0vLsoxGDE30/R04BOwtlgiYSIVePthWP5Wda7kkTn4oOo8cQekbovcttPOUK2R9CIUUAOswvC+vtP8NsGB/zvVpaop3pnZKjkV1Bjtf4f9/BAN64RTVZ9U3Stx6/RZR/5fb8ofIJ2fWtzwA2KDxEkWascE3807aEnygegWwWvE5Q4sF5c/UMYWY/uOh1U3qT4kbmfjqALuJ6eimpNVt3bwXRZFuAiHHxSNzSZvELev4EZxeQRFZhU+7md6qyv4YdUbJUzIqiH5lNXe3f9OKz4BC4XaLkLbSrwj3RVCLxGs0Oc7VXNVn1N9R1wpMgspPuU7fO8AbfQ/s3z3X4mrBnyF6izV0d7aGF3C9ed0sIY9j0PERQdW+hm+1/+tjf5Z3i5uF+EkuibEwFKMJ/oZa7K3FA5TvUt1nLjzA2aqDvcz+17+sxP978ayaHI6WmuM9w1YspBlcp4gLnxrTtud6YIAnVkCHK4JUGM4XhuAl8BzgzHWqTu8BAASWA5w+g5AjWlInGQhduoBJIIdsrpA4jgGewTHIACWAE0AEN8SWCR5VhYCgIIsAQ7nBKgxNhNfJuWXTiNECFDjF0DzJdDDSwCgXksASnoBRCaWE5BkIYAEZv4YYUBChAAJzPwxEoEo7w2QwMy/KLGZv+jDRwBgEGJtBiJZCCAyXRKnTiDJQgAJDP4FmQ3+gdEBXgIAIzD7cxz8JAtBMljBSnNK2fFiVvDTDvCwSrZHiTu773j/7xn+Z/+g2kNcUdAXR7rmRgUGPyFCiMKLVLuqjlCdrfqsuHr+94grU71enCe9b2nwjf7/7GfrxJ0rYGXBv6j6uGqWuFLjZZQFHy/5OPyoJwDJmMs2e9s5AMvF1fVfW2AHbr4UlvvveJOEOxgktSQfLAFIEjsazA6bsOO5rhd3Qs2zJXVme7k0jwazayjqaLCqzfyECKFwzAx/vepCccd1xRww9t2rxHnqp/rlR05r/s1ehAghixnfBpkdQ/VggrObXdOl/hpzOB7cBuKnvSg5DknzKtW5iQ78gfqt6nxxUYdWzf6yB2BfU9ycjpdInJLjPVgCMBxjxZ3hd6fq6YzWulag4/vizh0cO4zZn0pJr65IzkeShWBIdvGz1GOSr9PrcT+wdhlwbykW9eTwEUiC7cSdMnuLxCl1FcIasOPJDxww88co672tnXopXxvUAPOiz/ae9aqFwO5XneTXvSmX857gP7tJCBFCieygOlX1sFQ3Dv5EJG9/u3X7GpGckyQL1ZSXiMuwe6zCgz+3zTgxIxT4BGrm6bcQ35MM2OQq9nZFtASIDtRkzW/ptOsYsIUPoKJi7IQIIQiW2TdHit20g15wphVpQk/w0YFNks8SBhLnMNVqBmw2pnNDOJUYCmJP1Q8YsNmV5Y5Vlpx6AhXCzLkrpbytu3WZ+cuaJRsSN0SITyBzThNXeYeBW6y3v8zZsZkslHJCEySI1dv7FYO2EodzNiSdzUyQAVZg8/LIpr9991PiEo4eEVdFaI3/92P+Z89mNPhjJ8x0+WuIsYGIegKZcZTEyfSzzTiWh3+D6gLVCarpqsmq3bzs3wf6n33Cf/Z+SXczUkoDIFZBE3YRZoSt2W4quYPYVtxbVaeo9haXbtwqL/G/c4r/G+sSdPilZAI3JM7pRc0XIcuBxHmXH5BlDZCb/HeOL+jlNVN1s8Qv2JmyEyzWLsJewTGYNDYIryupM1iRUNtRODHAfdjfPM0vDZj507IECBEmzGElzP5W2daKbkwr4X7+UdyhIWU6C3MKf1FPAJ7H8v0/U0LDXy2tFeEsCnMcfqWkTr4xw3VuQ0gWAuW1qpWBZ347vmvnCPdm3/klCVtX36IQSzKd1eyaY4QINwkhwmR4b+AOYOG6XSLen3338sAvgBMzbv/m8eYxqiBRcjwyVujjqwEb+W5xobrY7CPu4NFQ93mVDF1aPJeXQLdw+EjtsMM8fiPhYvz/nNC9HifhcgWsQOqumfeFZnmxGCHC0DskYQiODDgoPi/tJfaExq7lCwFfdkdUoD80JF6IkGShCNjxWCFCZXY82NQE7/cN4o4FC7F/4byK9AlChDVhnOqbgRrzMun8FN6Q2DV9OtA927PcsSJ9I6YlQIiwJPZQ/SSQOXxQwvd9sIRJerJnuXuF+gf1BCrO/qrfB2jAb6tenvB9W7rwdwPc9+9UUyrWRxoS71h0LIHAvC2QiZfDWviCQJ32rRXsJ4QIK8oHAjSa1RJ4Zwb3fnSgZcBJFe0rzZLjMeoJUHI8AHa6778FaLAHVJMyuP/XiYtUFH3/Z1e4zzSXAzEOH6HkeMHYBqBPSZjMv1x2w90d4P4/6Z9tVWmWHI8RIiRZqEBGedOq6IYy59oOGdz/DoEcgd3+2VaZWJZAs9AolkABWDz8CgkTCx+Twf3bNV4f4P6vkDTzH0JYUDGiA1gCBTFa3BbdohvoGv+3c3gBXBPg/r+Yyf0XaQnEKjmOJTBCCyBEEZAbM7IAlge4/8/UxALoawmQLJSpD2BBgIa5Q/LYFmvXeGeA+7+k4k7AweiKbAk0GM7tY2HACwI0ip0oNDGD+99JdW+A+z/fP1up4UsgVslxMgY75MwADWKpxftncO9TJUwa9Edq3J+ayUIx6gmQLNQBx0vxW4Ht2K45Gdz7+/y1Fr0l+N0171MNPyPHCBGSLNQmb1Y9EaAxFkvasXC7tiUB7vsJ/0zrzniJU1mIEGGb2CnAqwI0xM8k7W2xdm0hsgBX+WcKbiaOkSy0AUugdaxa7l2B1mQpm8LHS5iw1QrVK+lW/SwBQoQJYwkrywI1wk1SzJl/IRxVNwe656VSrxyAVn0C1BNImNMDNY5ttT0mwfs9VsJsA7Zn+C90p0GhnkDC2Bl6fw7UALcnZhLbkufOQPf6iOoAutOwlhf1BBLESnf9T6CHbyfmnJ+IWWzXcJ6/phD3avUAX0Z3amk5EKueAMuBIQbGwoAP/2FJ43CQY/0sHeo+LQV4FN2pJUsgRsnxXhyDQ/MOcaW8Qj38X0vcKsEH+WsIdX+Pqg6nGyVvCbCLcAgsL/6OwA/fcgMOjOTj+FngezNfx0S6UduWAPUEEuJcCXuEtumXqqNKMpXtO+yorpWB78me2b/TfTq2BBYI9QSSwE7wfaCEh28bcD4c+A1s+QdnSJjNPoMdgbY33WfElkDZL4FmshDRgT7OwAUlPfz14kqHvVmKjRDY35qu+poUv9FnKF0sJP+MlC6JEyK0l06PEB14njdKmFLZQ2m1uDMEp4k7p7BT7Hft0M/F4k7nKev6H/DfC8W8BGJYAoQIB6ybLy25AUwPqa5VnewH1LaWB9v5z9hnT1F9Q7UmwnUvFkJ/IZYDMUKEOAY9+6juizCYmusys0Bsg9JVqk/4tfwHvM7w/3eV/8yDETpLU/ex9g/mGKSeQGROj9AAQxXYsMy9p72ekeILmHS65fR0qWfprzIYH8knsElIG34OSw/+VgIDLVV9S9I+/bgqlgAhwogcWrJDLReZ4/IQxmepPoFY9QRqbQlYaesPqZ5k0Perd3i61K/sd0xsEF4SyRLoqbslsKPq8wz8fsd+jWNMRrMEYiQLddfdEniN6nsMfrnNPwuIZwnEWA40Q4SNOj/8KeL2u9d18Fu9hNczBpN4CZhjcEOkl0CtlwOWtntvDQe/xfsPYuwlAyHCiFjdgPtrNPjtXo9gzCVHQ+LVE6h9stAM1T01GPw/FxcKBSwB6gkMwIpffr/Cg/8uocBnTpZAjBBh7TcQTVZdI/Fy8UPI0o2/6e8N8oB6AhGxdFirhrOmAoPfipd+XFx5NMiL2MlCtbYEbDvsTNWPJXxJsVAlvX7k74HCHnm/BBZJnHoCCyTNU7BKZQ/VRao/ZjT4/6C60F87VGc5ULZj0CpcnSWkiD931uAM1fUStsx4EceW2Vr/YH/NUD3HYNkhQts4x9HwHttDcLS4Kj+PJzTw/6K6QTULk63SxAoRXqkay+Pv3xCWPHS1apXEiRhYEZEH/DW8Q6j9hiUQtkL0fjz6rTHn2l7ithdbMY0/B34ZPO2/4xZxZcSmYOrXdgJaVKIlYNWqTuSxD4+lUe6vOknc9lrzwP9phC+EXu98tL/1ZdWp4jbvMNtDQ8qtLDRPcAa2jNXUs+PD36J6t+qjqiWq5aoVqp+K24yz2us+/38r/Gfssx9RHecdMK8U6vTB1liIsLukl8BSIZw8IsaIK7phb25LNLLEnFd47eT/r+E/M4bHBS0yQcpxDPICAEh4ORDaMcgSACBxSyBUshBOQIAaWwKEAQEyIUSyEIlAABlaAkVEB0gFBsjUJzDSZCE2AwFkjOUJXOwHcieDf76wtwQgayyvZK64hLN2jombKxwWA1AJzISfLi6Zxzz6gxW42ex/ttR/FrMfoGKYJ3+Kao64xJ5lXvP8/00RvP0AtbEKRnsx2wMAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAANSM/well6J9ml7v6wAAAABJRU5ErkJggg=='
    root = Tk()
    gui = SubtitleExtractorGUI(root)
    root.geometry("600x400")
    with open('logo.ico','wb') as f:
        f.write(b64decode(img))
    root.iconbitmap(default="logo.ico")
    remove("logo.ico")
    root.mainloop()