sent = "120"
lost = 6
loss_percent = (lost / int(sent)) * 100
print(f"Lost {lost} of {sent} packets ({loss_percent}%)")
print(type(loss_percent))
