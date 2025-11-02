from flask import Flask,render_template,request,flash
import cv2
import numpy as np
from flask_uploads import UploadSet,configure_uploads,IMAGES
import models as db
import datetime
import os

app=Flask(__name__,template_folder='templates')

photos=UploadSet('photos',IMAGES)
im='static/img/'
app.config['UPLOADED_PHOTOS_DEST']='static/img'
configure_uploads(app,photos)
@app.route('/test')
#def test():
#	return ("<h2>working</h2>")
@app.route('/<string:page_name>/')
def render_static(page_name):
  if(page_name.endswith(".html")):
    return render_template(page_name)
  else:
    return render_template("%s.html" %page_name)
def fun(im,glass_img):
 try:
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt.xml')
        eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
        image = (im)
        #glass_img = cv2.imread('g.jpeg')
        #glass_img=url
        centers=[]
        eyes=[]
        gray    =   cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray,1.3,4)
        for (x,y,w,h) in faces:
          roi_gray = gray[y:y+h, x:x+w]
          roi_color = image[y:y+h, x:x+w]
          eyes = eye_cascade.detectMultiScale(roi_gray)
        for (ex,ey,ew,eh) in eyes:
          centers.append((x+int(ex+0.5*ew), y+int(ey+0.5*eh)))
        if len(centers)>0:
          glasses_width = 2.16*abs(centers[1][0]-centers[0][0])
          overlay_img = np.ones(image.shape,np.uint8)*255
          h,w = glass_img.shape[:2]
          scaling_factor = glasses_width/w
          overlay_glasses = cv2.resize(glass_img,None,fx=scaling_factor,fy=scaling_factor,interpolation=cv2.INTER_AREA)
          x = centers[0][0] if centers[0][0]<centers[1][0] else centers[1][0]
          x   -=  0.26*overlay_glasses.shape[1]
          y   +=  0.85*overlay_glasses.shape[0]
          h,  w   =   overlay_glasses.shape[:2]
          overlay_img[int(y):int(y+h),    int(x):int(x+w)]    =   overlay_glasses
          gray_glasses    =   cv2.cvtColor(overlay_img,   cv2.COLOR_BGR2GRAY)
          ret,    mask    =   cv2.threshold(gray_glasses, 110,    255,    cv2.THRESH_BINARY)
          mask_inv    =   cv2.bitwise_not(mask)
          temp    =   cv2.bitwise_and(image,  image,  mask=mask)
          temp2   =   cv2.bitwise_and(overlay_img,    overlay_img,    mask=mask_inv)
          final_img   =   cv2.add(temp,   temp2)
          im=final_img
          
        else :
          print('face not found')
          #cv2.imshow('frame',im)
        cv2.imshow('press q to exit', im) 
        
 except:
     pass


@app.route('/',methods=['GET','POST'])
def upload():
  im='static/img/'
  if request.method=='POST' and 'photo' in request.files:
        filename=photos.save(request.files['photo'])
        face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_alt.xml')
        eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
        image = cv2.imread(im+filename)
        s=request.form['phto']
        glass_img = cv2.imread("try/"+s[1:])
        centers=[]
        eyes=[]
        gray    =   cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray,1.3,5)
        for (x,y,w,h) in faces:
          roi_gray = gray[y:y+h, x:x+w]
          roi_color = image[y:y+h, x:x+w]
          eyes = eye_cascade.detectMultiScale(roi_gray)
        for (ex,ey,ew,eh) in eyes:
          centers.append((x+int(ex+0.5*ew), y+int(ey+0.5*eh)))
        if len(centers)>0:
          glasses_width = 2.16*abs(centers[1][0]-centers[0][0])
          overlay_img = np.ones(image.shape,np.uint8)*255
          h,w = glass_img.shape[:2]
          scaling_factor = glasses_width/w
          overlay_glasses = cv2.resize(glass_img,None,fx=scaling_factor,fy=scaling_factor,interpolation=cv2.INTER_AREA)
          x = centers[0][0] if centers[0][0]<centers[1][0] else centers[1][0]
          x   -=  0.26*overlay_glasses.shape[1]
          y   +=  0.85*overlay_glasses.shape[0]
          h,  w   =   overlay_glasses.shape[:2]
          overlay_img[int(y):int(y+h),    int(x):int(x+w)]    =   overlay_glasses
          gray_glasses    =   cv2.cvtColor(overlay_img,   cv2.COLOR_BGR2GRAY)
          ret,    mask    =   cv2.threshold(gray_glasses, 110,    255,    cv2.THRESH_BINARY)
          mask_inv    =   cv2.bitwise_not(mask)
          temp    =   cv2.bitwise_and(image,  image,  mask=mask)
          temp2   =   cv2.bitwise_and(overlay_img,    overlay_img,    mask=mask_inv)
          final_img   =   cv2.add(temp,   temp2)
          ot='static/'+filename+'output.jpg'
          cv2.imwrite(ot,final_img)
          return render_template('out.html',img1='/static/'+filename+'output.jpg',img2=s)
        else :
          return('face not found')
  elif request.method=='POST' and request.form.get('try')!='' and 'try' in request.form:
    return render_template('lhome.html',url=request.form.get('try'))
  elif request.method=='POST' and request.form.get('buy')!='' and 'buy' in request.form:
    return render_template('buy.html',url=request.form.get('buy'),price=request.form.get('price'))
  elif request.method=='POST' and request.form.get('buynow')!='' and 'buynow' in request.form:
    return render_template('buy.html',url=request.form.get('url'),price=request.form.get('price'),msg="Your order is placed..... We will contact you soon....")
    #return("welcome")
  elif request.method=='POST' and request.form.get('frame')!='' and 'frame' in request.form:
    return render_template('frames.html')
  elif request.method=='POST' and request.form.get('cmt')!='' and 'cmt' in request.form:
    return render_template('cmt.html',cmnts=db.retrievecmnts())
  elif request.method=='POST' and request.form.get('cap')!='' and 'cap' in request.form:
   cap = cv2.VideoCapture(0)
   while(True):
        ret, im = cap.read()
        s=request.form['cap']
        glass_img = cv2.imread("try/"+s[1:])
        fun(im,glass_img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
              break
   cap.release()
   cv2.destroyAllWindows()
   return render_template('lhome.html',url=request.form.get('cap'))
  elif request.method=='POST' and request.form.get('feed')!='' and 'feed' in request.form:
    name=request.form.get('name')
    mail=request.form.get('mail')
    topic=request.form.get('topic')
    cmt=request.form.get('cmnt')
    dat=str(datetime.datetime.now().date())
    return render_template('cmt.html',msg=db.insertcmnt(name=name,mail=mail,topic=topic,cnt=cmt,dat=dat),cmnts=db.retrievecmnts())
  else:
    return render_template('index.html')
	

 
 
if __name__=='__main__':
    app.secret_key='many random bytes'
    app.run(debug=True)
