from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_http_methods

from .models import PaketLatihan


@login_required
def daftar_latihan(request):
    paket = PaketLatihan.objects.filter(aktif=True).order_by("judul")
    return render(request, "latihan/daftar.html", {"paket": paket})


@login_required
@require_http_methods(["GET", "POST"])
def kerjakan(request, paket_id):
    paket = get_object_or_404(PaketLatihan, pk=paket_id, aktif=True)
    soal = list(paket.soal.order_by("pk"))
    konteks = {"paket": paket, "soal": soal}

    if request.method == "POST" and soal:
        hasil = []
        for item in soal:
            jawaban = request.POST.get(f"soal_{item.pk}")
            hasil.append({
                "soal": item,
                "jawaban": jawaban if jawaban in ("A", "B", "C", "D") else None,
                "benar": jawaban == item.kunci_jawaban,
            })

        jumlah_benar = sum(item["benar"] for item in hasil)
        konteks.update({
            "hasil": hasil,
            "jumlah_benar": jumlah_benar,
            "nilai": round(jumlah_benar / len(soal) * 100, 2),
        })

    return render(request, "latihan/kerjakan.html", konteks)