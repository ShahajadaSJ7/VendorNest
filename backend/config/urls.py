from django.contrib import admin
from django.urls import path

admin.site.site_header = "VendorNest review"
admin.site.site_title = "VendorNest"
admin.site.index_title = "Trade licences and Verified+"

from accounts.views import (
    LoginView,
    MeView,
    OtpLoginView,
    NidStubView,
    VendorListView,
    VerificationDecideView,
    VerificationQueueView,
    VerificationRequestView,
    VerifiedPlusView,
)
from billing.views import (
    CancelPlanView,
    SubscribeView,
    TierView,
    VerifyOtpView,
    ReferralClaimView,
    WaiverDecideView,
    WaiverListView,
)
from gateway.views import (
    SimulatorMetaView,
    SimulatorSmsView,
    SimulatorUssdView,
    charging_notification,
    sms_receive,
    sms_report,
    subscription_notify,
    ussd_receive,
)
from marketplace.views import (
    AwardView,
    BidView,
    ComparisonPdfView,
    CompleteView,
    FeaturedBoostView,
    HealthView,
    RateView,
    VerifiedReachView,
    InviteView,
    OpenBidsView,
    TenderDetailView,
    TenderListView,
    WorkOrderPdfView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", HealthView.as_view()),
    path("api/auth/login/", LoginView.as_view()),
    path("api/auth/otp/", OtpLoginView.as_view()),
    path("api/auth/me/", MeView.as_view()),
    path("api/vendors/", VendorListView.as_view()),
    path("api/verification/request/", VerificationRequestView.as_view()),
    path("api/verification/queue/", VerificationQueueView.as_view()),
    path("api/verification/<int:user_id>/decide/", VerificationDecideView.as_view()),
    path("api/verification/nid/", NidStubView.as_view()),
    path("api/verification/verified-plus/", VerifiedPlusView.as_view()),
    path("api/tenders/", TenderListView.as_view()),
    path("api/tenders/<int:pk>/", TenderDetailView.as_view()),
    path("api/tenders/<int:pk>/invite/", InviteView.as_view()),
    path("api/tenders/<int:pk>/open/", OpenBidsView.as_view()),
    path("api/tenders/<int:pk>/award/", AwardView.as_view()),
    path("api/tenders/<int:pk>/complete/", CompleteView.as_view()),
    path("api/tenders/<int:pk>/rate/", RateView.as_view()),
    path("api/tenders/<int:pk>/boost/", FeaturedBoostView.as_view()),
    path("api/tenders/<int:pk>/verified-reach/", VerifiedReachView.as_view()),
    path("api/tenders/<int:pk>/comparison.pdf", ComparisonPdfView.as_view()),
    path("api/tenders/<int:pk>/work-order.pdf", WorkOrderPdfView.as_view()),
    path("api/bids/", BidView.as_view()),
    path("api/billing/tiers/", TierView.as_view()),
    path("api/billing/subscribe/", SubscribeView.as_view()),
    path("api/billing/verify-otp/", VerifyOtpView.as_view()),
    path("api/billing/cancel/", CancelPlanView.as_view()),
    path("api/referrals/claim/", ReferralClaimView.as_view()),
    path("api/waivers/", WaiverListView.as_view()),
    path("api/waivers/<int:pk>/decide/", WaiverDecideView.as_view()),
    path("api/applink/ussd/receive/", ussd_receive),
    path("api/applink/sms/receive/", sms_receive),
    path("api/applink/sms/report/", sms_report),
    path("api/applink/subscription/notify/", subscription_notify),
    path("api/applink/caas/charging-notification/", charging_notification),
    path("api/simulator/meta/", SimulatorMetaView.as_view()),
    path("api/simulator/sms/", SimulatorSmsView.as_view()),
    path("api/simulator/ussd/step/", SimulatorUssdView.as_view()),
]
