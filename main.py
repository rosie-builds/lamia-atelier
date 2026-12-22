# -*- coding: utf-8 -*-
from build import build_home, build_shop, build_collections, build_products, data_js
from build_static import (build_atelier, build_appointments, build_journal, build_faq,
                          build_contact, build_size_guide, build_legal, build_cart_checkout,
                          build_admin, build_404, build_credits)

data_js()
build_home()
build_shop()
build_collections()
build_products()
build_atelier()
build_appointments()
build_journal()
build_faq()
build_contact()
build_size_guide()
build_legal()
build_cart_checkout()
build_admin()
build_404()
build_credits()
print("build complete")
