/** @odoo-module **/
import {Interaction} from '@web/public/interaction';
import {registry} from '@web/core/registry';
import {rpc} from "@web/core/network/rpc";
import {renderToElement} from "@web/core/utils/render";

export class HotelRoom extends Interaction {
    static selector = ".categories_section";
     setup(){
        this.pageContainer = document.querySelector(".categories_section")
    }
    async willStart() {
        this.result = await rpc('/get_product_categories', {});
        console.log("fghjk",this.result)
    }
    start() {
        if (this.result) {
            console.log("qwer", this.result)
            const content = renderToElement("hotel_management_system.category_data", {
                    result: this.result,
            });
             this.el.replaceChildren(content);
        }
    }
}
registry.category("public.interactions").add("hotel_management_system.hotel_rooms", HotelRoom);

