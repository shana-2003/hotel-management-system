import {Interaction} from '@web/public/interaction';
import {registry} from '@web/core/registry';
import {rpc} from "@web/core/network/rpc";
import {renderToElement} from "@web/core/utils/render";

export class HotelImages extends Interaction {
    static selector = ".hotel_gallery";

    setup() {
        this.pageContainer = document.querySelector(".hotel_gallery")
    }

    async willStart() {
        this.result = await this.waitFor(rpc('/latest_hotel_images', {}))
    }

    start() {
        const content =
            renderToElement("hotel_management_system.hotel_gallery", {
                result: this.result,
            });
        this.el.replaceChildren(content);
        const carouselEl = this.el.querySelector('.carousel');
        if (carouselEl && window.Carousel) {
            const carouselInstance = new window.Carousel(carouselEl, {
                ride: 'carousel',
                interval: 3000,
            });
            carouselInstance.cycle();
        }
    }
}

registry
    .category("public.interactions")
    .add("hotel_management_system.hotel_images", HotelImages);

