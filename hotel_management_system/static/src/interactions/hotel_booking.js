import {Interaction} from '@web/public/interaction';
import {registry} from '@web/core/registry';
import {rpc} from "@web/core/network/rpc";

// import {ShowPassword} from "../../../../../addons/web/static/src/public/show_password";
export class CounterInteraction extends Interaction {
    static selector = ".booking-form";

    setup() {
        this.data = []
        this.check_in = "";
        this.expected_days = "";
        this.room_type = "single";
        this.facility_type = []
        console.log(this.facility_type)
        console.log("Counter initialized");
    }

    dynamicContent = {
        ".check_in_date": {
            "t-on-input": (ev) => {
                this.check_in = ev.target.value;
                console.log("check_in:", this.check_in)
            }
        },
        ".expected_days_of_stay": {
            "t-on-input": (ev) => {
                this.expected_days = ev.target.value;
                console.log("expected_days:", this.expected_days)
            }
        },
        ".bed_type": {
            "t-on-input": (ev) => {
                this.room_type = ev.target.value;
                console.log("room_type:", this.room_type)
            }
        },
        ".facility_type": {
            "t-on-input": (ev) => {
                this.facility_type = ev.target.value;
                console.log("facility_type:", this.facility_type)
            }
        },
        ".submit_button": {
            "t-on-click": () => this.confirmBooking()
        }
    };

    async confirmBooking() {
        if (this.check_in != "") {
            console.log("check_in: ", this.check_in)
            console.log("facility: ", this.facility_type)
            const data = await this.waitFor(rpc("/website/customer/create", {
                    'check_in': this.check_in,
                    'expected_days_of_stay': this.expected_days,
                    'bed_type': this.room_type,
                    'facility_type': this.facility_type,
                }
            ));
            window.location.href = "/website/customer/success";
        }
    }
}

registry.category("public.interactions").add("hotel_management_system.room_booking", CounterInteraction);

