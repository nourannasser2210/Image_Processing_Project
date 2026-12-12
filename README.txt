فلاتر مشروع Image Processing

فكّي الضغط وانقلي الـ24 ملف Python إلى فولدر المشروع نفسه جنب cow.jpeg وgrayscale.py. افتحي أي ملف واضغطي Run. سيبي الملفات في نفس الفولدر عشان Average وGaussian يستخدموا Convolution، وإزالة النويز تستخدم Median. كل ملف فيه دالة العملية وجزء التجربة تحت if __name__ == "__main__".

المكتبات المطلوبة: numpy وmatplotlib وscikit-image. مكتبة pathlib موجودة مع Python. لو المكتبات بتشتغل في مشروعك، تقدري تعملي Run مباشرة. لو ناقصة، نفّذي في Terminal جوّه PyCharm:
python -m pip install numpy matplotlib scikit-image

اسم التثبيت scikit-image، واسم الاستيراد skimage.
لو img_as_ubyte عليها خط أحمر في ملف binary.py القديم، استخدمي:
from skimage import io
from skimage.util import img_as_ubyte

ترتيب الملفات ومصادرها
لاب ٣
- subtraction.py: اطرحي 50 من قيمة البكسل، والحد الأدنى صفر.
- multiplication.py: اضربي قيمة البكسل في 2، والحد الأقصى 255.
- division.py: اقسمي قيمة البكسل على 2.
- complement.py: احسبي 255 ناقص قيمة البكسل.
- brightness_adjustment.py: تطبيق مبني على الجمع والطرح في اللاب. offset الموجب يفتح والسالب يغمّق.

لاب ٤
- histogram_computation.py: احسبي تكرار كل درجة.
- image_blending.py: اجمعي قيم الصورتين مع حد أقصى 255.
- weighted_blending.py: ادمجي الصورتين بوزن 60% للأولى و40% للتانية.
في ملفي الدمج، ممكن تحطي صورة تانية اسمها other.jpeg جنب cow.jpeg. من غيرها بيستخدموا صورة astronaut من scikit-image.

لاب ٥
- histogram_stretching.py: افردي درجات الصورة بين 0 و255. الصورة ذات الدرجة الواحدة بترجع زي ما هي.

لاب ٧
- mean_filter.py: متوسط نافذة 3×3.
- median_filter.py: القيمة اللي في النص بعد ترتيب قيم نافذة 3×3.
- minimum_filter.py: أقل قيمة في النافذة.
- maximum_filter.py: أكبر قيمة في النافذة.

لاب ٨
- convolution.py: اضربي عناصر النافذة في عناصر الكيرنل واجمعي النواتج. هنا بنقلب الكيرنل عشان تعمل Convolution مع أي كيرنل.
- average_smoothing.py: كيرنل تنعيم بأوزان متساوية.
- gaussian_smoothing.py: كيرنل تنعيم بوزن أكبر في النص.
- salt_pepper_noise_generation.py: اختاري بكسلات عشوائية وحوليها لأسود أو أبيض. نسبة 20% هنا من الصورة كلها، وكل مكان بيتختار مرة واحدة.
- salt_pepper_noise_removal.py: طبّقي Median على الصورة المشوّشة.
- dilation.py: وسّعي المناطق الفاتحة.
- erosion.py: صغّري المناطق الفاتحة.
- opening.py: Erosion وبعدها Dilation لإزالة النقط الفاتحة الصغيرة.
- closing.py: Dilation وبعدها Erosion لملء الفجوات الغامقة الصغيرة.

لاب ٩
- otsu_thresholding.py: احسبي العتبة تلقائيًا من درجات الصورة. استخدمت > عشان الدرجة اللي تساوي عتبة Otsu تبقى ضمن المجموعة الغامقة.

من متطلبات المشروع
- floyd_steinberg_dithering.py: حوّلي كل بكسل لأسود أو أبيض وانقلي خطأ التقريب للجيران بالنسب 7/16 و3/16 و5/16 و1/16. ده تنفيذ مستقل للخوارزمية.
