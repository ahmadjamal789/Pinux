---
title: "Pinux"
github: "https://github.com/ahmadjamal789/Pinux"
description: "A Raspberry pi 5 Mini pc"
created_at: "2026-11-30"
total_time: "35h 30m"
---

# December 3, 2026: Planning
<!-- fabricate:entry 4567 -->

I'm building my own small Linux computer around a Raspberry Pi 5 that I can carry anywhere and plug into any screen. I plan to use this mini PC to handle atleast most of my task like 3D cad designs, PCB designs, Programming and pretty much any thing I would want to do with a computer.


I thought of making it have it's own backup system like a laptop and can last long. but I also wanted it to be as small as possible so I had to cancel out the battery idea.

So basically I to use the mini PC I have to connect it to a screen or any display (television, tablet, phone, monitor, any display) and then power it using a power bank or any power source and it works.

I need it to be as strong as possible so I have to consider three things the memory, cooling system and RAM size.

For this mini PC to be able to handle those tasks the raspberry pi 5 RAM size needs to be about 8GB or 16GB RAM. I might probably use 8GB RAM.

for the memory I am going to be using and 512gb NVMe ssd for storage and 64gb or 128gb for the operating software.
![](https://fabricate.hackclub-assets.com/135918a0fe8bd92b0c9f45444b7b187f5f88ed47e1ef5715b20657393cee4c4e/image-png/image.png)


![](https://fabricate.hackclub-assets.com/7b3545a00ab63018507a7b6a84c7fd5122d41416dba3b945985d400d6d1f451e/image-png/image.png)





for the cooling I will be using Freenove Active Cooler. 
![](https://fabricate.hackclub-assets.com/92edc9af9f28b835a2f19643c7433fabbaa5ad387e91b4cacf3f53070a8e8e9a/image-png/image.png)


basically I will be designing the casing on onshape.

**Total time spent: 5h**

# December 4, 2026: The Casing
<!-- fabricate:entry 4678 -->

So I have been working on building the casing for this mini PC for three days now. I wanted the whole build to be as small as possible so I had to think of a way to stack and arrange every components and utilize every space. I had to consider each systems especially the cooling system.

So for the casing I decided to make it 4 parts the chassis which is the front, bottom and the back side then the right and left side and finally the top.
 

![](https://fabricate.hackclub-assets.com/0435769aa670d6b48af440b3890597bf4c041d71e60070f2fa5dd28d662580f8/image-png/image.png)

With all that decide I decide to start building. To make it as small as possible I had to make it (100 x 72 x 95)mm in size.

![](https://fabricate.hackclub-assets.com/f426a56667486fda310f353fdb082e88731e7c4d48956eaaca6e0b277eee539a/image-png/image.png)


I managed to do this after a lot of failure and redoings...

being the first time of designing something which actually requires me to get the pcb design. I was thinking how will I design a whole circuit board on onshape and how long will it take ?

But the I turn to my honorable assistant(claude) on how to get the PCB done then I got the link to the raspberry pi 5 offical page and was able to get the .STEP file and then import it into my workspace.

and also did the same for most of the other parts that was already done by the producer or someone on the internet.
![](https://fabricate.hackclub-assets.com/436f9ab8fd2ac7c0c26a63ece63c8ce07e57bb9272945ed96fcc95413ab0d9f9/image-png/image.png)

![](https://fabricate.hackclub-assets.com/f9d0a8825bb978021c92db7971c9811704d6ba069faf61e6369869cd06c0f482/image-png/image.png)


next I had to check if the raspberry pi 5 fit into the case perfectly. Luckily for me it did. then I have to worry about the others next. 

I intend to place the ssd extension module below the raspberry pi 5 and then the heat sink and the two fans on the raspberry pi 5.

and this is what it looks like.....
![](https://fabricate.hackclub-assets.com/aa23c25f97a8ac533c15f3caabe4a3f7cc9e5d6d3b6ac02e1f1a437d8421a72e/image-png/Screenshot%20from%202026-12-04%2004-01-14.png)

![](https://fabricate.hackclub-assets.com/0dae90fe364e57b9bd189d7d16ac07db3c6efba3e14a41ceb2d0fd32b44137c5/image-png/Screenshot%20from%202026-12-04%2004-01-44.png)

I spent two days on this..

**Total time spent: 14h**

# December 5, 2026: Completed the Design and Preparing for 3D printing
<!-- fabricate:entry 4729 -->

SO today I built the remaining three sides, the lid, right and left side.

I wanted to be able to see what was  going on inside the mini PC so I made the three sides have a Glassy feature so we could see all that was inside the mini PC.


![](https://fabricate.hackclub-assets.com/7ab9ed5217884e963a91c5072ba9cc236922a3b0eb5b64c77cdaa334663dd668/image-png/image.png)
Right side
![](https://fabricate.hackclub-assets.com/8b5bd2c4dfe433436ac9f35f9889ec081d0e63b288eb673a886ae6c219faa935/image-png/image.png)
Left side
![](https://fabricate.hackclub-assets.com/1fd60d562217bedf4d9594e86cf5b184b92e8f6c203ce55d6c89471c195f9fd9/image-png/image.png)
The Lid 

Then I added the remaining components, The speaker, Oled display....

![](https://fabricate.hackclub-assets.com/937240b2f6ef78573aa5ec3b34bdcfc210b4eed2112d65d434d535d9cc0e7092/image-png/image.png)

and assembled everything together

![](https://fabricate.hackclub-assets.com/e42d960a14c4a754222eef132f58cc8f3bfb9842e12be7a6e3dd593f9e1a02fb/image-png/image.png)

![](https://fabricate.hackclub-assets.com/0388b2afc598dfa8610861d67f4cd16d535551596135b56aa7e75d072f8f2c1d/image-png/image.png)

![](https://fabricate.hackclub-assets.com/de5126cb71114c100b8549b556567e6eac079d7febe2ff8cde64020f9dea7edc/image-png/image.png)



Now that I have completed the design, we should start building...

First I have to think of the kind of material I want the casing to be

So, I decided to use black MJF PA12 nylon for the chassis, because it's strong, heat-resistant and prints accurately. For the two side panels and the lid, I decided to use 3 mm smoked dark cast acrylic, because it's see-through, hides dust and scratches, and laser cuts cleanly.

I don't have a 3D printer so I have to get to from any 3D printing service platform

I checked on JLC3DP and I guess thats where I am going to get it from...

**Total time spent: 7h**

# December 5, 2026 (entry 2): Completed the Design and Preparing for 3D printing
<!-- fabricate:entry 4730 -->

SO today I built the remaining three sides, the lid, right and left side.

I wanted to be able to see what was  going on inside the mini PC so I made the three sides have a Glassy feature so we could see all that was inside the mini PC.


![](https://fabricate.hackclub-assets.com/7ab9ed5217884e963a91c5072ba9cc236922a3b0eb5b64c77cdaa334663dd668/image-png/image.png)
Right side
![](https://fabricate.hackclub-assets.com/8b5bd2c4dfe433436ac9f35f9889ec081d0e63b288eb673a886ae6c219faa935/image-png/image.png)
Left side
![](https://fabricate.hackclub-assets.com/1fd60d562217bedf4d9594e86cf5b184b92e8f6c203ce55d6c89471c195f9fd9/image-png/image.png)
The Lid 

Then I added the remaining components, The speaker, Oled display....

![](https://fabricate.hackclub-assets.com/937240b2f6ef78573aa5ec3b34bdcfc210b4eed2112d65d434d535d9cc0e7092/image-png/image.png)

and assembled everything together

![](https://fabricate.hackclub-assets.com/e42d960a14c4a754222eef132f58cc8f3bfb9842e12be7a6e3dd593f9e1a02fb/image-png/image.png)

![](https://fabricate.hackclub-assets.com/0388b2afc598dfa8610861d67f4cd16d535551596135b56aa7e75d072f8f2c1d/image-png/image.png)

![](https://fabricate.hackclub-assets.com/de5126cb71114c100b8549b556567e6eac079d7febe2ff8cde64020f9dea7edc/image-png/image.png)



Now that I have completed the design, we should start building...

First I have to think of the kind of material I want the casing to be

So, I decided to use black MJF PA12 nylon for the chassis, because it's strong, heat-resistant and prints accurately. For the two side panels and the lid, I decided to use 3 mm smoked dark cast acrylic, because it's see-through, hides dust and scratches, and laser cuts cleanly.

I don't have a 3D printer so I have to get to from any 3D printing service platform

I checked on JLC3DP and I guess thats where I am going to get it from...

**Total time spent: 7h**

# December 19, 2026: Making changes
<!-- fabricate:entry 6924 -->

So, my project was sent for some changes. I managed to complete them and add the schematics for the design. 

I will have to Use Print Legion for the 3D printing as it is more cheaper than JLC3DP. So I sent my design and waiting for replies.

and I also added a cad folder that has the 3D design in .STL format. So it can be viewed from the repo.

![](https://fabricate.hackclub-assets.com/b668d37d3c7c2b5155c428c41eb21c7a45ffb110c984c18520390b7b9af11d76/image-png/image.png)
![](https://fabricate.hackclub-assets.com/1d4702224b26072e48cd97417607a8c0bd93e1e252f1c1366ab312ee5793e93a/image-png/image.png)

**Total time spent: 2h 30m**
